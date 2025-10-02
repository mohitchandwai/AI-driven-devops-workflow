# ai-review-script.py (True AI Simulator)
import sys
import json

REPORT_FILE = 'ai_analysis_report.json'

print("--- AI Code Review Initiated (Reading External Analysis) ---")

try:
    with open(REPORT_FILE, 'r') as f:
        report = json.load(f)
except FileNotFoundError:
    print(f"ERROR: AI report file '{REPORT_FILE}' not found.")
    sys.exit(1)
except json.JSONDecodeError:
    print(f"ERROR: Failed to parse JSON report in '{REPORT_FILE}'.")
    sys.exit(1)

status = report.get('status', 'PASS')
severity = report.get('severity', 'LOW')
details = report.get('details', 'No critical issues found.')

print(f"AI STATUS: {status} | SEVERITY: {severity}")
print(f"Details: {details}")
print("-" * 30)


# CRITICAL AI GATE: If the AI flags a Critical or High issue, fail the build.
if status == "FAIL" and severity in ["CRITICAL", "HIGH"]:
    print("AI RATING: CRITICAL - FAILING BUILD due to high-severity issue identified by AI model.")
    sys.exit(1) 
else:
    print("AI RATING: PASS. Issues found are below the critical threshold.")
    sys.exit(0)