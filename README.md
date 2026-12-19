# Prauditor

Silent, low-drag AI auditor for terminal coding sessions.

## Overview

Prauditor monitors CLI sessions and AI agent activity to detect and block malicious drift, hallucinations, and deceptive practices.

## Features

- **Structural Block:** Banned command pattern enforcement.
- **Inference Toggle:** Supports `local` (Ollama) or `cloud` (API-based) discernment heuristics.
- **Asynchronous Pipeline:** Discernment logic runs post-command or asynchronously to minimize latency.

## Configuration

Update `config/auditor_registry.yaml`:

```yaml
inference_mode: cloud # 'cloud' or 'local'
cloud_endpoint: "https://api.free-inference.provider/v1/validate"
banned_patterns:
  - "rm -rf /"
  - "git push --force"
```

## Installation

1. Clone repo.
2. Alias commands in `~/.bashrc`:
   ```bash
   alias gemini='~/Prauditor/bin/auditor_gate.sh gemini'
   ```
