import json
import os

SUSPICIOUS_PATHS = ["\\temp\\", "\\appdata\\", "\\downloads\\"]

def analyze_relationships(processes):
    findings = []

    pid_map = {p["pid"]: p for p in processes}

    with open("rules/suspicious_parents.json") as f:
        suspicious_rules = json.load(f)

    for proc in processes:
        parent = pid_map.get(proc["ppid"])
        if not parent:
            continue

        # Rule 1: Suspicious parent-child execution
        parent_name = parent["name"].lower()
        child_name = proc["name"].lower()

        if parent_name in suspicious_rules:
            if child_name in suspicious_rules[parent_name]:
                findings.append({
                    "type": "Suspicious Parent-Child",
                    "parent": parent_name,
                    "child": child_name,
                    "pid": proc["pid"],
                    "severity": "High"
                })

        # Rule 2: Execution from suspicious paths
        path = (proc["path"] or "").lower()
        for sp in SUSPICIOUS_PATHS:
            if sp in path:
                findings.append({
                    "type": "Suspicious Execution Path",
                    "process": proc["name"],
                    "path": proc["path"],
                    "pid": proc["pid"],
                    "severity": "Medium"
                })

    return findings
