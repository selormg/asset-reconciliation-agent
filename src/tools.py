from checks import load_data

roster, assets, edr = load_data()

PENDING_ACTIONS = []

def draft_email(to, subject, body):
    PENDING_ACTIONS.append({
        "type": "email",
        "to": to,
        "subject": subject,
        "body": body,
    })
    return {"status": "Draft saved. It will NOT be sent until a human approves it"}

def create_ticket(hostname, priority, title, description):
    PENDING_ACTIONS.append({
        "type": "ticket",
        "hostname": hostname,
        "priority": priority,
        "title": title,
        "description": description
    })
    return {"status": "Ticket drafted. It will NOT be added to the queue unti a human approves it."}


def lookup_employee(employee_id):
    matches = roster[roster["employee_id"] == employee_id]
    if matches.empty:
        return{"error": f"No employee found with ID {employee_id}"}
    return matches.iloc[0].fillna("").to_dict()

def lookup_device(hostname):
    asset_matches = assets[assets["hostname"] == hostname]
    edr_matches = edr[edr["hostname"] == hostname]
    if asset_matches.empty:
        asset_record = None
    else:
        asset_record = asset_matches.iloc[0].fillna("").to_dict()
    if edr_matches.empty:
        edr_record = None
    else:
        edr_record = edr_matches.iloc[0].fillna("").to_dict()

    return {
        "hostname": hostname,
        "in_inventory": not asset_matches.empty,
        "asset_record": asset_record,
        "edr_record": edr_record
    }

if  __name__ == "__main__":
    draft_email("IT Asset Team", "Test subject", "Test body")
    create_ticket("ACME-LT-00246", "Critical", "Test title", "Test description")
    print(PENDING_ACTIONS)