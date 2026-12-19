# Prauditor

Silent, low-drag AI auditor for terminal coding sessions.

## Overview

Prauditor monitors CLI sessions and AI agent activity to detect and block malicious drift, hallucinations, and deceptive practices.

## Installation

1. Clone repo locally.
2. Initialize with `git init`.
3. Add to your `.bashrc` or `.bash_aliases`:
   ```bash
   alias gemini='~/Prauditor/bin/audit_hook.sh gemini'
   alias codex='~/Prauditor/bin/audit_hook.sh codex'
   ```

## Components

- `engine.py`: Core validation and blocking logic.
- `registry/auditor_registry.yaml`: Structural rules and enforcement configuration.
- `bin/audit_hook.sh`: Interception entry point.

## Setup

1. Ensure `SwarmComms` is accessible.
2. Configure `auditor_registry.yaml` with required enforcement rules.
