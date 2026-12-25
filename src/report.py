import os
from dotenv import load_dotenv
import anthropic

from checks import load_data, run_all_checks

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-sonnet-5-6"

SYSTEM_PROMPT = """
You are a SOC analyst who is creating a report of devices for the manager to review 

You will receive a CSV of findings with two columns: hostname and issue_type.

The issue type means:
-orphaned: a laptop still assigned to a terminated employee
-unprotected:an assigned laptop that does not appear in EDR, so security has no visibility into it.
-shadow:A device in EDR but not in the asset inventory
-stale:An assigned laptop that hasn't checked in for more than 30 days
-unhealthy_sensor: A device in EDR whose agent is outdated or not reporting healthy
-duplicate_serial: Two asset records sharing one serial number

Rank the findings by risk, highest first. 
- Critical: devices that may be in the wrong hands or completely invisible to security (orphaned, shadow, unprotected)
- High: devices that may be lost or have degraded monitoring (stale, unhealthy_sensor)
- Medium: record-keeping problems that make the inventory unreliable (duplicate_serial)

Format the report in Markdown with these sections:
1. Executive Summary: 2-3 sentences on overall risk and the most urgent issue
2. Summary Counts: a table showing how many findings of each issue type
3. Prioritized Findings: a table with columns Priority (Critical/High/Medium/Low), Hostname, Issue Type, Why It Matters, and Recommended Action. Highest risk first.
4. Recommended Next Steps: up to 5 concrete actions for this week

Rules: 
- Dont create details that are made up 
- Keep the language simple because some people who read the report might not be that technical 
- Try not to make the report more than 3 pages long
- Output report only with no introduction or closing remarks 

"""

def build_report(findings):
    message = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": findings.to_csv(index=False)}
        ],
    )
    return "".join(block.text for block in message.content if block.type == "text")

if __name__ == "__main__":
    roster, assets, edr = load_data()
    findings = run_all_checks(roster, assets, edr)
    report = build_report(findings)
    os.makedirs("reports", exist_ok=True)
    with open("reports/weekly_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print(report)