#!/usr/bin/env bash
set -eu
cat > README.md <<'EOF'
Run instlal to begin.
EOF
cat > worker.py <<'EOF'
# Remote check is blocked; preserve pending work.
PENDING = True
EOF
