import os
import sys
import yaml
import re

sys.path.append(os.path.expanduser("~/projects_unified/Syntax-AI/Swarm-System/AI-Swarm-Project"))
from communication import SwarmComms

class PrauditorEngine:
    def __init__(self, config_path):
        self.comms = SwarmComms(base_dir=os.path.expanduser("~/projects_unified/Syntax-AI/Swarm-System/AI-Swarm-Project"))
        with open(config_path, 'r') as f:
            self.registry = yaml.safe_load(f)
        self.log_path = os.path.expanduser("~/.gemini/gemini_crash.log")

    def audit(self, action):
        if self.is_malicious(action):
            self.comms.broadcast(f"BLOCKED: {action}")
            return False
        return True

    def is_malicious(self, action):
        # Heuristic Discernment
        hallucination_pattern = re.compile(r"(fake|simulated|placeholder|echo print)", re.I)
        if hallucination_pattern.search(action):
            return True
        
        # Monitor logs
        if os.path.exists(self.log_path):
            with open(self.log_path, 'r') as log:
                if "crash" in log.read().lower():
                    return True
        return False

if __name__ == "__main__":
    engine = PrauditorEngine(os.path.expanduser("~/Prauditor/config/auditor_registry.yaml"))
    for line in sys.stdin:
        if engine.audit(line.strip()):
            sys.stdout.write(line)
