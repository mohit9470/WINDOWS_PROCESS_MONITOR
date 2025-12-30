from modules.process_monitor import get_active_processes
from modules.parent_child_analyzer import analyze_relationships
from modules.service_auditor import audit_services
from modules.alert_engine import generate_alerts
from modules.reporter import generate_report

def main():
    processes = get_active_processes()
    process_findings = analyze_relationships(processes)

    service_findings = audit_services()

    all_findings = process_findings + service_findings

    generate_alerts(all_findings)
    generate_report(all_findings)

if __name__ == "__main__":
    main()
