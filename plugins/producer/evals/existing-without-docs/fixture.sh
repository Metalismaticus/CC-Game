#!/usr/bin/env bash
set -eu
cat > main.py <<'EOF'
import argparse
p = argparse.ArgumentParser()
p.add_argument("number", type=int)
print(p.parse_args().number * 2)
EOF
