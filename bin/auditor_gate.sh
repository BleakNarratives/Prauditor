#!/bin/bash
# Prauditor active gate
# Usage: auditor_gate <command>

if [ -z "$1" ]; then
    exit 0
fi

if python3 ~/Prauditor/src/auditor/engine.py --validate "$1"; then
    "$@"
else
    echo "BLOCKED: $1" >&2
    exit 1
fi
