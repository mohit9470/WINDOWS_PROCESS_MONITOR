import os
from datetime import datetime

def generate_report(findings):
    os.makedirs("output", exist_ok=True)

    with open("output/final_report.txt", "w") as f:
        f.write("Windows Service & Process Monitoring Report\n")
        f.write("=" * 50 + "\n")
        f.write(f"Generated: {datetime.now()}\n\n")

        high = [x for x in findings if x["severity"] == "High"]
        medium = [x for x in findings if x["severity"] == "Medium"]

        f.write(f"Total Findings: {len(findings)}\n")
        f.write(f"High Severity: {len(high)}\n")
        f.write(f"Medium Severity: {len(medium)}\n\n")

        for alert in findings:
            f.write(str(alert) + "\n")
