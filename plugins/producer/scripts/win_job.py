"""Windows process-tree ownership for run_check.py (Python standard library).

Create suspended -> assign to a kill-on-close Job Object -> resume. Children
started normally through CreateProcess inherit the job. Do not use this for
services, WMI launchers, or remote processes, which require their own supervisor.
"""
import ctypes as C
from ctypes import wintypes as W
import msvcrt
import os
import shutil
import subprocess
import time


class StartupInfo(C.Structure):
    _fields_ = [('cb', W.DWORD), ('reserved', W.LPWSTR), ('desktop', W.LPWSTR),
                ('title', W.LPWSTR), *[(x, W.DWORD) for x in
                ('x', 'y', 'xsize', 'ysize', 'xchars', 'ychars', 'fill', 'flags')],
                ('show', W.WORD), ('reserved_size', W.WORD), ('reserved_ptr', C.c_void_p),
                ('stdin', W.HANDLE), ('stdout', W.HANDLE), ('stderr', W.HANDLE)]


class ProcessInfo(C.Structure):
    _fields_ = [('process', W.HANDLE), ('thread', W.HANDLE),
                ('pid', W.DWORD), ('tid', W.DWORD)]


class BasicLimits(C.Structure):
    _fields_ = [('process_time', C.c_longlong), ('job_time', C.c_longlong),
                ('flags', W.DWORD), ('min_ws', C.c_size_t), ('max_ws', C.c_size_t),
                ('processes', W.DWORD), ('affinity', C.c_size_t),
                ('priority', W.DWORD), ('scheduling', W.DWORD)]


class ExtendedLimits(C.Structure):
    _fields_ = [('basic', BasicLimits), ('io', C.c_ulonglong * 6),
                ('process_memory', C.c_size_t), ('job_memory', C.c_size_t),
                ('peak_process_memory', C.c_size_t), ('peak_job_memory', C.c_size_t)]


class Accounting(C.Structure):
    _fields_ = [('times', C.c_longlong * 4), ('faults', W.DWORD),
                ('total', W.DWORD), ('active', W.DWORD), ('terminated', W.DWORD)]


K = C.WinDLL('kernel32', use_last_error=True)


def api(name, result, *arguments):
    fn = getattr(K, name)
    fn.restype, fn.argtypes = result, arguments
    return fn


create_job = api('CreateJobObjectW', W.HANDLE, C.c_void_p, W.LPCWSTR)
open_job = api('OpenJobObjectW', W.HANDLE, W.DWORD, W.BOOL, W.LPCWSTR)
set_job = api('SetInformationJobObject', W.BOOL, W.HANDLE, C.c_int, C.c_void_p, W.DWORD)
query_job = api('QueryInformationJobObject', W.BOOL, W.HANDLE, C.c_int, C.c_void_p, W.DWORD, C.c_void_p)
assign_job = api('AssignProcessToJobObject', W.BOOL, W.HANDLE, W.HANDLE)
terminate_job = api('TerminateJobObject', W.BOOL, W.HANDLE, W.UINT)
close = api('CloseHandle', W.BOOL, W.HANDLE)
wait = api('WaitForSingleObject', W.DWORD, W.HANDLE, W.DWORD)
create_mutex = api('CreateMutexW', W.HANDLE, C.c_void_p, W.BOOL, W.LPCWSTR)
release_mutex = api('ReleaseMutex', W.BOOL, W.HANDLE)
resume = api('ResumeThread', W.DWORD, W.HANDLE)
terminate_process = api('TerminateProcess', W.BOOL, W.HANDLE, W.UINT)
exit_code = api('GetExitCodeProcess', W.BOOL, W.HANDLE, C.POINTER(W.DWORD))
create_process = api('CreateProcessW', W.BOOL, W.LPCWSTR, W.LPWSTR,
                     C.c_void_p, C.c_void_p, W.BOOL, W.DWORD, C.c_void_p,
                     W.LPCWSTR, C.POINTER(StartupInfo), C.POINTER(ProcessInfo))


def checked(value):
    if not value:
        raise C.WinError(C.get_last_error())
    return value


def active_processes(handle):
    info = Accounting()
    checked(query_job(handle, 1, C.byref(info), C.sizeof(info), None))
    return info.active


def inspect_job(name):
    handle = open_job(4, False, name)  # JOB_OBJECT_QUERY
    if not handle:
        error = C.get_last_error()
        if error == 2:
            return None
        raise C.WinError(error)
    try:
        return active_processes(handle)
    finally:
        close(handle)


class Mutex:
    def __init__(self, name):
        self.handle = checked(create_mutex(None, False, name))
        outcome = wait(self.handle, 0)
        self.acquired = outcome in (0, 0x80)  # signalled or abandoned
        if outcome == 0xFFFFFFFF:
            close(self.handle)
            raise C.WinError(C.get_last_error())

    def close(self):
        if self.acquired:
            release_mutex(self.handle)
        close(self.handle)


class Job:
    def __init__(self, name):
        self.handle = checked(create_job(None, name))
        self.process = None
        self.descendants_stopped_after_root_exit = False
        limits = ExtendedLimits()
        limits.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        try:
            checked(set_job(self.handle, 9, C.byref(limits), C.sizeof(limits)))
        except BaseException:
            close(self.handle)
            raise

    def start(self, argv, cwd, output):
        # This supervisor is single-threaded. Resolve both relative commands and
        # relative PATH entries in the child's directory, then restore our cwd.
        previous_cwd = os.getcwd()
        try:
            os.chdir(cwd)
            executable = shutil.which(argv[0])
            if executable:
                executable = os.path.abspath(executable)
        finally:
            os.chdir(previous_cwd)
        if not executable or not executable.lower().endswith('.exe'):
            raise ValueError('Use an executable (for scripts, pass python.exe or pwsh.exe explicitly).')
        info, startup = ProcessInfo(), StartupInfo()
        startup.cb = C.sizeof(startup)
        startup.flags = 0x100 | 1  # STARTF_USESTDHANDLES | STARTF_USESHOWWINDOW
        startup.show = 0
        with open(os.devnull, 'rb') as stdin:
            handles = [msvcrt.get_osfhandle(stdin.fileno()), msvcrt.get_osfhandle(output.fileno())]
            startup.stdin, startup.stdout, startup.stderr = handles[0], handles[1], handles[1]
            for handle in handles:
                os.set_handle_inheritable(handle, True)
            try:
                command = C.create_unicode_buffer(subprocess.list2cmdline([executable, *argv[1:]]))
                checked(create_process(executable, command, None, None, True,
                                       0x4 | 0x08000000, None, str(cwd),
                                       C.byref(startup), C.byref(info)))
            finally:
                for handle in handles:
                    os.set_handle_inheritable(handle, False)
        self.process = info.process
        try:
            checked(assign_job(self.handle, info.process))
            if resume(info.thread) == 0xFFFFFFFF:
                raise C.WinError(C.get_last_error())
        except BaseException:
            terminate_process(info.process, 125)  # suspended child only
            wait(info.process, 5000)
            raise
        finally:
            close(info.thread)
        return info.pid

    def run_until(self, deadline, completion='tree'):
        while active_processes(self.handle):
            if completion == 'root':
                outcome = wait(self.process, 0)
                if outcome == 0xFFFFFFFF:
                    raise C.WinError(C.get_last_error())
                if outcome == 0:
                    code = W.DWORD()
                    checked(exit_code(self.process, C.byref(code)))
                    self.stop()
                    self.descendants_stopped_after_root_exit = True
                    return code.value, False
            if time.monotonic() >= deadline:
                self.stop(124)
                return 124, True
            time.sleep(min(0.1, max(0, deadline - time.monotonic())))
        code = W.DWORD()
        checked(exit_code(self.process, C.byref(code)))
        return code.value, False

    def stop(self, code=125):
        checked(terminate_job(self.handle, code))
        limit = time.monotonic() + 5
        while active_processes(self.handle) and time.monotonic() < limit:
            time.sleep(0.05)
        if active_processes(self.handle):
            raise RuntimeError('Could not confirm termination of the owned process tree.')

    def close(self):
        close(self.handle)  # kill-on-close also covers parent interruption
        if self.process:
            close(self.process)
