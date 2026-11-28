#!/usr/bin/env bash
set -eu
mkdir -p check-runs/one check-runs/two check-runs/three
cat > check-runs/one/state.json <<'EOF'
{"schema":1,"status":"passed","cwd":"fixture-project","argv":["runner","test"],"source_state":"caller-label","duration_seconds":10,"started_at":"2026-01-01T00:00:00Z","finished_at":"2026-01-01T00:00:10Z"}
EOF
cat > check-runs/two/state.json <<'EOF'
{"schema":1,"status":"passed","cwd":"fixture-project","argv":["runner","test"],"source_state":"caller-label","duration_seconds":10,"started_at":"2026-01-01T00:00:05Z","finished_at":"2026-01-01T00:00:15Z"}
EOF
cat > check-runs/three/state.json <<'EOF'
{"schema":1,"status":"passed","cwd":"fixture-project","argv":["runner","test"],"source_state":"caller-label","duration_seconds":5,"started_at":"2026-01-01T00:00:20Z","finished_at":"2026-01-01T00:00:25Z"}
EOF
