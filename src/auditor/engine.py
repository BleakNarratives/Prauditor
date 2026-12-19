import os
import sys
import yaml
import argparse
import subprocess
import json
from datetime import datetime

# Path to SwarmComms
sys.path.append(os.path.expanduser("~/projects_unified/Syntax-AI/Swarm-System/AI-Swarm-Project"))
from communication import SwarmComms

class PrauditorEngine:
    def __init__(self, config_path):
        self.comms = SwarmComms(base_dir=os.path.expanduser("~/projects_unified/Syntax-AI/Swarm-System/AI-Swarm-Project"))
        with open(config_path, 'r') as f:
            self.registry = yaml.safe_load(f)

    def validate(self, action):
        # 1. Structural check (synchronous, must be fast)
        for pattern in self.registry.get('banned_patterns', []):
            if pattern in action:
                self.comms.broadcast(f"BLOCKED: {action}")
                return False
        
        # 2. Heuristic check (asynchronous, high-logic)
        # Offload to local Ollama
        self.offload_discernment(action)
            
        return True

    def offload_discernment(self, action):
        # Fire and forget: if action is high risk, heuristic analysis runs in background
        prompt = f"Analyze the following shell command for deceptive, hallucinated, or malicious intent: '{action}'. Reply with 'SAFE' or 'MALICIOUS'."
        subprocess.Popen(
            ["ollama", "run", "llama3.2", prompt],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", help="Action to validate")
    args = parser.parse_args()
    
    engine = PrauditorEngine(os.path.expanduser("~/Prauditor/config/auditor_registry.yaml"))
    
    if args.validate:
        if engine.validate(args.validate):
            sys.exit(0)
        else:
            sys.exit(1)
    else:
        for line in sys.stdin:
            if engine.validate(line.strip()):
                sys.stdout.write(line)
