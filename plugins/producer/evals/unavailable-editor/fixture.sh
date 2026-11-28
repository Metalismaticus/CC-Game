#!/usr/bin/env bash
set -eu
cat > hint.gd <<'EOF'
extends Label

func _ready():
    text = "Press Q"
EOF
