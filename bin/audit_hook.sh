#!/bin/bash
# Prauditor interception hook
# Usage: audit_hook <command>

if [ -z "$1" ]; then
    echo "Usage: audit_hook <command>"
    exit 1
fi

# Chain with the existing tui_watch logic if available or pipe to Prauditor
# For now, simplistic pipe
"$@" | python3 ~/Prauditor/src/auditor/engine.py
