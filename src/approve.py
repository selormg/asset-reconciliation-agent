import json

with open("outputs/pending_actions.json", encoding="utf-8") as f:
    actions = json.load(f)

approved = []

for i, action in enumerate(actions, start=1):
    print(f"\n--- Action {i} of {len(actions)}: {action['type'].upper()}---")

    if action["type"] == "email":
        print(f"To: {action['to']}")
        print(f"Subject: {action['subject']}")
        print(action["body"])
    else:
        print(f"Hostname: {action['hostname']}")
        print(f"Priority: {action['priority']}")
        print(f"Title: {action['title']}")
        print(action["description"])

    choice = input("Approve? (y/n): ").strip().lower()
    if choice == "y":
        approved.append(action)

    
with open("outputs/approved_actions.json", "w", encoding="utf-8") as f:
        json.dump(approved, f, indent=2)
print(f"\nApproved {len(approved)} of {len(actions)} actions. ")

    