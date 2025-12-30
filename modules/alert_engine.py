from datetime import datetime
import os

def generate_alerts(findings):
    os.makedirs("output", exist_ok=True)

    with open("output/alerts.log", "a") as f:
        for alert in findings:
            log = f"[{datetime.now()}] {alert['severity']} - {alert}\n"
            f.write(log)
