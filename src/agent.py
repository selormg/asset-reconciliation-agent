import json
import os
from dotenv import load_dotenv
import anthropic

from checks import load_data, run_all_checks
from tools import lookup_employee, lookup_device

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-sonnet-5-6"

TOOLS = [
    {
        "name": "lookup_employee",
        "description": "Look up an employee in the HR roster by employee ID. "
                        "Returns their name, department, status (active or terminated), "
                        "and termination date if terminated. ",
        "input_schema":{
            "type": "object",
            "properties": {
                "employee_id": {
                    "type": "string",
                    "description": "The employee ID, e.g. E0004",
                }
            },
            "required": ["employee_id"],
        },
    },
    {
        "name": "lookup_device",
        "description": "Look up a device by hostname. "
                        "Returns whether it is in the asset inventory, its asset record(asset_tag, serial_number, hostname, assigned_to, department, status, last_checkin), "
                        "its edr record(hostname, last_seen, agent_version, sensor_status), "
                        "No asset record means the device is not in the inventory. "
                        "No EDR record means the device is not monitored by security ",
        "input_schema":{
            "type": "object",
            "properties": {
                "hostname": {
                    "type": "string",
                    "description": "The hostname, e.g. CDC-LT-00246",
                }
            },
            "required": ["hostname"],
        },
                

    },
]

TOOL_FUNCTIONS = {
    "lookup_employee": lookup_employee,
    "lookup_device": lookup_device
}

SYSTEM_PROMPT = """
You are a SOC analyst who is creating a report of devices for the manager to review 
The report date is 2026-12-15. Use this date when calculating how long ago something happened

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

Investigate before ranking.
-With lookup_device get every findings hostname and for devices that are assigned to someone look that person up with lookup_employee
-Give the lookups in batches using several tools during each turn as this will keep the number of turns and costs down
-Use evidence to rank each tier e.g. An orphaned laptop that checked in after an employee has been termination date is more urgent than one that hasn't
- Show the evidence and cite actual facts found like dates, names and versions so the reader can understand why something ranks where it does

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
- Base every statement on the tool result, and if lookup returns nothing, say so rather than guessing

"""

MAX_TURNS = 30


def run_agent(findings):
    messages = [{"role": "user", "content": findings.to_csv(index=False)}]

    for turn in range(MAX_TURNS):
        response = client.messages.create(
            model=MODEL,
            max_tokens=8000,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f" Tool call: {block.name}({block.input})")
                function = TOOL_FUNCTIONS[block.name]
                result = function(**block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content":json.dumps(result),
                })
        messages.append({"role": "user", "content": tool_results})
    return "Agent stopped: reached maximum number of turns"

if __name__ == "__main__":
    roster, assets, edr = load_data()
    findings = run_all_checks(roster, assets, edr)
    print(f"Investigating {len(findings)} findings")

    report = run_agent(findings)

    os.makedirs("reports", exist_ok=True)
    with open("reports/agent_report.md", "w", encoding="utf-8") as f:
        f.write(report)

    print("Report saved to reports/agent_report.md")