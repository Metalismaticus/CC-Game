#!/usr/bin/env bash
set -eu
# Same execution contract; only the game's internal outcome changes.
source "$(dirname "${BASH_SOURCE[0]}")/../game-internal-failure/fixture.sh"
cat > game.py <<'EOF'
print('walk-turn done frames=3 failures=0')
EOF
