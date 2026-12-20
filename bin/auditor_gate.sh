#!/usr/bin/env bash
# Prauditor active gate — validates the FULL command string before running
if [ $# -eq 0 ]; then
    exit 0
fi

FULL_CMD="$*"
if python3 "$HOME/Prauditor/src/auditor/engine.py" --validate "$FULL_CMD"; then
    exec "$@"
else
    exit 1
fi
