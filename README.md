## Windows Service & Process Monitoring Agent

**Cyber Security Internship Project**

---

## 📌 Project Overview

The System Monitoring Framework is a Windows-based security monitoring solution developed to observe, analyze, and detect suspicious behavior related to system processes and services. The framework focuses on identifying abnormal execution patterns, unauthorized processes, and suspicious startup services that may indicate malware activity, persistence mechanisms, or privilege escalation attempts.

The project adopts a **rule-based and behavior-focused detection approach**, similar to techniques used in real-world Security Operations Centers (SOC). The system does not rely on artificial intelligence or machine learning, ensuring transparency, explainability, and ease of analysis.

---

## 🎯 Project Objectives

* Monitor active Windows processes in real time
* Analyze parent–child process relationships
* Audit Windows startup services for suspicious entries
* Detect unauthorized or high-risk processes
* Generate severity-based alerts
* Produce a consolidated system monitoring report

---

## 🔍 Key Features

* Real-time process enumeration
* Parent–child execution chain analysis
* Startup service auditing
* Rule-based unauthorized process detection
* Alert logging with severity classification
* Final monitoring report generation

---

## 🧠 Detection Approach

The framework uses deterministic, rule-based detection logic instead of AI or signature-based techniques. This ensures:

* Clear reasoning behind every alert
* Reduced false positives
* Easy validation during audits and reviews

The focus is on **behavioral indicators** commonly abused by attackers.

---

## 🏗 System Architecture Overview

The framework is modular and consists of the following components:

* **Process Monitoring Module** – Enumerates active processes and collects metadata
* **Parent–Child Analysis Module** – Detects abnormal execution chains
* **Service Auditing Module** – Audits startup and background services
* **Detection Engine** – Applies rule-based detection logic
* **Logging & Reporting Module** – Records alerts and generates reports

---

## 📁 Project File Structure

```
Windows_Process_Monitor/
│
├── main.py
│
├── modules/
│   ├── process_monitor.py
│   ├── parent_child_analyzer.py
│   ├── service_auditor.py
│   ├── alert_engine.py
│   └── reporter.py
│
├── rules/
│   ├── suspicious_parents.json
│   └── whitelist.txt
│
├── output/
│   ├── alerts.log
│   └── final_report.txt
│
├── README.md
└── requirements.txt
```

This structure ensures modularity, readability, and scalability.

---

## 🛠 Tools and Technologies Used

* **Programming Language:** Python
* **Operating System:** Microsoft Windows
* **Monitoring Techniques:**

  * Process enumeration
  * Service auditing
  * Behavioral rule-based detection
* **Reporting:** File-based logging and report generation

---

## 📦 Required Python Modules (pip Imports)

The following Python modules are required to run this project:

```bash
pip install psutil
pip install pywin32
```

**Module Purpose:**

* `psutil` – Used for process enumeration and system monitoring
* `pywin32` – Used for interacting with Windows services and system APIs

*(All other modules used are part of Python’s standard library.)*

---

## 📊 Project Outputs

* Suspicious parent–child process detection logs
* Unauthorized or high-risk process alerts
* Startup service audit results
* Timestamped alert logs
* Final consolidated system monitoring report

---

## 📸 Screenshots Included

The documentation includes screenshots of:

* Framework execution
* Suspicious process detection
* Alert logs
* Final monitoring report

---

## 🎓 Learning Outcomes

* Understanding Windows process and service internals
* Hands-on experience with system-level monitoring
* Knowledge of malware persistence techniques
* Familiarity with SOC-style detection workflows
* Defensive cybersecurity engineering skills

---

## ⚠ Disclaimer

This project is developed strictly for **educational and defensive cybersecurity purposes only**.

---

## ✅ Conclusion

The System Monitoring Framework provides a practical approach to endpoint security monitoring. By combining process analysis, parent–child relationship tracking, and service auditing, the framework enhances system visibility and helps identify suspicious behavior effectively.

