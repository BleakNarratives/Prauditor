#!/usr/bin/env python3
"""PrauditorEngine: fast, deterministic, zero-dependency command gate."""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

DEFAULT_CONFIG = os.path.expanduser("~/Prauditor/config/auditor_registry.yaml")
DEFAULT_LEDGER = os.path.expanduser("~/Prauditor/ledger/audit.jsonl")

DEFAULT_BANNED = [
    "rm -rf /",
    "rm -rf ~/*",
    "rm -rf ~",
    "git push --force",
    "git push -f",
    "chmod 777",
    "dd if=/dev/zero",
    "mkfs.",
    ":(){:|:&};:",
]


def load_banned_patterns(config_path):
    patterns = []
    if not os.path.exists(config_path):
        return list(DEFAULT_BANNED)
    try:
        import yaml  # optional
        with open(config_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        if isinstance(data, dict):
            reg = data.get("registry") if isinstance(data.get("registry"), dict) else data
            bp = reg.get("banned_patterns") or data.get("banned_patterns") or []
            if isinstance(bp, list):
                patterns = [str(x).strip() for x in bp if str(x).strip()]
    except Exception:
        in_banned = False
        with open(config_path, "r", encoding="utf-8") as f:
            for raw in f:
                line = raw.strip()
                if line.startswith("banned_patterns:"):
                    in_banned = True
                    continue
                if in_banned:
                    if line.startswith("-"):
                        val = line[1:].strip().strip('"').strip("'")
                        if val:
                            patterns.append(val)
                    elif line and not line.startswith("#"):
                        in_banned = False
    return patterns or list(DEFAULT_BANNED)


class PrauditorEngine:
    def __init__(self, config_path=DEFAULT_CONFIG, ledger_path=DEFAULT_LEDGER):
        self.config_path = config_path
        self.ledger_path = ledger_path
        self.banned = load_banned_patterns(config_path)

    def _log(self, status, action, matched=None):
        try:
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            rec = {
                "ts": datetime.now(timezone.utc).isoformat(),
                "status": status,
                "action": action,
                "matched": matched,
            }
            with open(self.ledger_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
        except OSError:
            pass

    def validate(self, action):
        cmd = " ".join(action.split())
        if not cmd:
            return True
        for pattern in self.banned:
            if pattern in cmd:
                self._log("BLOCKED", cmd, pattern)
                print(f"PRAUDITOR BLOCKED (matched '{pattern}'): {cmd}", file=sys.stderr)
                return False
        return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", help="Full command string to validate")
    parser.add_argument("--config", default=DEFAULT_CONFIG)
    args = parser.parse_args()

    engine = PrauditorEngine(config_path=args.config)
    if args.validate is not None:
        sys.exit(0 if engine.validate(args.validate) else 1)

    blocked = False
    for line in sys.stdin:
        if engine.validate(line):
            sys.stdout.write(line)
        else:
            blocked = True
    sys.exit(1 if blocked else 0)
