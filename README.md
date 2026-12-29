# Asset Reconciliation Agent
 
An AI agent that cross-checks HR records, IT asset inventory, and EDR (endpoint security) data to find laptops that have fallen through the cracks, then ranks them by risk and drafts tickets and emails for a human to approve.
 
## The Problem
 
HR, IT asset management, and security tools each keep their own records, and they often disagree. When they do, devices slip through the gaps: a laptop still active months after its owner left the company, a machine on the network that nobody issued, or an assigned laptop that security can't see at all. Each of these is a real security risk, and each one is invisible if you only look at one system at a time.
 
I track about 300 laptops in my day job, and I built this to automate the cross-checks I'd want to run every week.
 
## How It Works
 
```
generate_data.py  →  checks.py  →  agent.py  →  approve.py
synthetic data       6 rule-based    AI agent           human reviews
+ answer key         checks, scored  investigates,      and approves
                                     ranks, drafts      each action
                                     tickets & emails
```
 
1. **Generate data:** builds a synthetic HR roster (150 employees), asset inventory (300 laptops), and EDR device list, then deliberately plants 23 security problems and records each one in an answer key.
2. **Detect:** six rule-based checks scan the data, and a scoring function grades the results against the answer key automatically.
3. **Investigate:** a Claude agent receives the findings, uses lookup tools to pull each device's and employee's records, ranks the findings by risk using that evidence, and writes a report. It also drafts a ticket for every finding and an email wherever a person needs to act.
4. **Approve:** nothing the agent drafts is sent. A review script shows each draft to a human, and only approved actions are saved.
 
### What it detects
 
| Issue | Meaning | Tier |
|---|---|---|
| orphaned | A laptop still assigned to a terminated employee | Critical |
| unprotected | An assigned laptop that doesn't appear in EDR, so security can't see it | Critical |
| shadow | A device in EDR that isn't in the asset inventory | Critical |
| stale | An assigned laptop that hasn't checked in for more than 30 days | High |
| unhealthy_sensor | A device whose EDR agent is outdated or not reporting healthy | High |
| duplicate_serial | Two asset records sharing one serial number | Medium |
 
## Results
 
**Detection (rule-based checks):** 23/23 planted issues found, 100% recall, 100% precision.
 
The checks are exact rules run against seeded data, so a perfect score is the expected baseline rather than the headline. The scoring harness exists so that any change, such as messier data or new checks, is measured against the answer key instead of eyeballed.
 
**Agent quality:**
- The agent ranked findings within each tier using evidence. Example: it placed an orphaned laptop that checked in **129 days** after its owner's termination above one that checked in **69 days** after, and moved one whose last check-in was the same day as the termination to the bottom of the tier, since it may simply have been returned.
- It connected findings on its own, noticing that one employee owned both an unprotected laptop and one with an outdated EDR agent, and suggested fixing both together.
- Rule-following: emails about orphaned devices went to the IT Asset Team, never to the terminated employee.
- Fact-check: [TODO: e.g. "Spot-checked N facts in the report against the source CSVs: 0 hallucinations."]
 
**Actions:** one run drafted 35 actions (23 tickets and 12 emails). All were held for human review.
 
**Cost:** [TODO: about $38 per full agent run, from the Claude Console usage page]
 
## Sample Output
 
From the agent's report:
 
| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | ACME-LT-00201 | Orphaned | Holly Wood (Physical Security) was terminated 2026-07-28. Laptop checked in 2026-12-04, 129 days later. | Lock or isolate now, confirm who has it, recover it, and review account activity. |
| Critical | ACME-LT-00040 | Unprotected | Assigned to James Brown (IT, active). Checked in 2026-12-14 but has no EDR record, so it is in use without security visibility. | Install EDR today and scan. |
| High | AMCE-LT-00271 | Stale | Brian Cox DVM (Finance, active). No check-in since 2026-09-21 (85 days). May be lost. | Confirm with user that they have it; lock if not found. |
| Medium | ACME-LT-00022 | Duplicate serial | Shares serial 6XC99727IEW with ACME-LT-00053. | Check the physical serial and correct the wrong record. |
 
A drafted email (held for approval):
 
> **To:** Scott Cole
> **Subject:** Please confirm you have laptop ACME-LT-00273
>
> Hello Scott,
>
> Laptop ACME-LT-00273 has not checked in since 2026-10-29. Please reply to confirm you have it, then connect it to the network. If it is lost or stolen, tell IT Security right away.
>
> Thank you.
 
All names and records are synthetic, generated with Faker.
 
## Design Decisions
 
- **Deterministic checks before AI.** Detection is done by plain Python rules, which are fast, free, and verifiable against the answer key. The LLM is used only where judgment helps: investigating, ranking, and writing.
- **Tools only read or draft.** The agent can look records up, and it can draft tickets and emails, but it has no tool that sends or creates anything. Each draft tool's response tells the agent plainly that nothing was sent, which keeps its report honest about what it actually did.
- **Human approval.** Every drafted action needs an explicit "y" from a person before it goes anywhere. An agent that can draft actions shouldn't be able to execute them unreviewed.
- **A turn limit on the agent loop.** The loop stops after a fixed number of turns, so a misbehaving run can't loop forever or run up costs.
- **The API key stays out of the code.** It's loaded from a `.env` file that is excluded from Git.
 
## How to Run
 
1. Clone the repo and create a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root with your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```
3. Run the pipeline:
   ```
   python src/generate_data.py
   python src/checks.py
   python src/agent.py
   python src/approve.py
   ```
 
## Limitations and Next Steps
 
- **Synthetic data.** The results show the pipeline works end to end. They don't show how it would perform on messy real-world data.
- **A known quirk.** Laptops are assigned to employees at random, so some employees end up with several laptops. Capping assignments per employee would make the data more realistic.
- **Tougher tests.** Add tricky non-problems, such as a laptop that checked in exactly 30 days ago or a terminated employee's laptop that was properly returned, to measure false positives.
- **Real integrations.** Pull asset data from a ServiceNow developer instance through its REST API, and send approved tickets back to it.
 
## Tech Stack
 
Python, pandas, Faker, Anthropic Claude API (tool use)