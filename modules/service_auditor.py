import psutil

SUSPICIOUS_SERVICE_PATHS = [
    "\\temp\\",
    "\\appdata\\",
    "\\downloads\\"
]

def audit_services():
    findings = []

    for service in psutil.win_service_iter():
        try:
            info = service.as_dict()
            path = (info.get("binpath") or "").lower()

            for sp in SUSPICIOUS_SERVICE_PATHS:
                if sp in path:
                    findings.append({
                        "type": "Suspicious Service Path",
                        "service": info["name"],
                        "path": info["binpath"],
                        "severity": "High"
                    })

        except Exception:
            continue

    return findings
