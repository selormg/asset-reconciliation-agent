import random 
from datetime import date, timedelta

import pandas as pd
from faker import Faker


#--- Reproducibility----
SEED = 42
random.seed(SEED)
Faker.seed(SEED)
fake = Faker()

#---Settings---
TODAY = date(2026,12,15)
NUM_EMPLOYEES = 150
TERMINATION_RATE = 0.12
DEPARTMENTS = ['IT', 'Finance', 'Research', 'Physical Security', 'Testing']
NUM_ASSETS = 300
ASSIGNED_RATE = 0.85
CURRENT_AGENT_VERSION = "7.14.2"
NUM_ORPHANED = 4
NUM_UNPROTECTED = 4
NUM_SHADOW = 3
NUM_STALE = 4
NUM_UNHEALTHY = 4
OUTDATED_AGENT_VERSION = "6.9.0"
NUM_DUPLICATE_PAIRS = 2

def generate_hr_roster():
    employees = []

    for i in range(NUM_EMPLOYEES):
        employee_id = f"E{i + 1:04d}"
        name = fake.name()
        department = random.choice(DEPARTMENTS)

        if random.random() < TERMINATION_RATE:
            status = "terminated"
            termination_date = fake.date_between(start_date= TODAY - timedelta(days=180), end_date= TODAY)
        else:
            status = "active"
            termination_date = None
        employees.append({
            "employee_id": employee_id,
            "name": name,
            "department": department,
            "status": status,
            "termination_date": termination_date,

        })
    return pd.DataFrame(employees)


def generate_assets(roster):
    active = roster[roster["status"] == "active"]
    assets = []
    active_list = active.to_dict("records")

    for i in range(NUM_ASSETS):
        asset_tag = f"AT{i + 1:05d}"
        hostname = f"CDC-LT-{i + 1:05d}"
        serial_number = fake.bothify("6XC#####???").upper()

        if random.random() < ASSIGNED_RATE:
            employee = random.choice(active_list)
            assigned_to = employee["employee_id"]
            department = employee["department"]
            status = "assigned"
            last_checkin = fake.date_between(start_date= TODAY - timedelta(days=14), end_date= TODAY)
        else:
            assigned_to = None
            department = None
            status = "in_stock"
            last_checkin = None
        assets.append({
            "asset_tag": asset_tag,
            "serial_number": serial_number,
            "hostname": hostname,
            "assigned_to": assigned_to,
            "department": department,
            "status": status,
            "last_checkin": last_checkin
        })
    return pd.DataFrame(assets)

def generate_edr(assets):
    assigned = assets[assets["status"] == "assigned"]
    assigned_list = assigned.to_dict("records")
    edr = []
    for asset in assigned_list:
        edr.append({
            "hostname": asset["hostname"],
            "last_seen": asset["last_checkin"],
            "agent_version": CURRENT_AGENT_VERSION,
            "sensor_status": "healthy"

        })
    return pd.DataFrame(edr)

def plant_issues(roster, assets, edr):
    answer_key = []

    #----Orphaned_assets----
    terminated = roster[roster["status"] == "terminated"]
    terminated_list = terminated.to_dict("records")
    assigned_rows = assets[assets["status"] == "assigned"].index.tolist()
    orphan_rows = random.sample(assigned_rows, NUM_ORPHANED)
    for row in orphan_rows:
        assigned_rows.remove(row)
        employee = random.choice(terminated_list)
        assets.loc[row, "assigned_to"] = employee["employee_id"]
        assets.loc[row, "department"] = employee["department"]

        answer_key.append({
            "asset_tag": assets.loc[row, "asset_tag"],
            "hostname": assets.loc[row, "hostname"],
            "issue_type": "orphaned",
            
        })
    
    
    #---Unprotected devices---
    unprotected_rows = random.sample(assigned_rows, NUM_UNPROTECTED)
    for row in unprotected_rows:
        assigned_rows.remove(row)
        hostname = assets.loc[row, "hostname"]
        edr = edr[edr["hostname"] != hostname]

        answer_key.append({
            "asset_tag": assets.loc[row, "asset_tag"],
            "hostname": hostname,
            "issue_type": "unprotected",

        })
    

    #---Shadow devices----
    shadow_devices = []
    for i in range(NUM_SHADOW):
        hostname = fake.bothify("DESKTOP-###????").upper()
        shadow_devices.append({
            "hostname": hostname,
            "last_seen": fake.date_between(start_date= TODAY - timedelta(days=14), end_date=TODAY ),
            "agent_version": CURRENT_AGENT_VERSION,
            "sensor_status": "healthy"
        })
        answer_key.append({
            "asset_tag": None,
            "hostname": hostname,
            "issue_type": "shadow"
        })
    edr = pd.concat([edr, pd.DataFrame(shadow_devices)], ignore_index=True)
    
    #----Stale devices---
    stale_rows = random.sample(assigned_rows, NUM_STALE)
    for row in stale_rows:
        assigned_rows.remove(row)
        hostname = assets.loc[row, "hostname"]
        old_date = fake.date_between(start_date = TODAY - timedelta(days=120), end_date=TODAY - timedelta(days=45))

        assets.loc[row, "last_checkin"] = old_date
        edr.loc[edr["hostname"] == hostname, "last_seen"] = old_date

        answer_key.append({
            "asset_tag": assets.loc[row, "asset_tag"],
            "hostname": hostname,
            "issue_type": "stale"
        })
    #---- Unhealthy sensors ----
    unhealthy_rows = random.sample(assigned_rows, NUM_UNHEALTHY)
    for row in unhealthy_rows:
        assigned_rows.remove(row)
        hostname = assets.loc[row, "hostname"]

        if random.random() < 0.5:
            edr.loc[edr["hostname"] == hostname, "agent_version"] = OUTDATED_AGENT_VERSION
        else:
            edr.loc[edr["hostname"] == hostname, "sensor_status"] = "offline"

        answer_key.append({
            "asset_tag": assets.loc[row, "asset_tag"],
            "hostname": hostname,
            "issue_type": "unhealthy_sensor"
        })
    #----Duplicate serials-----
    for i in range(NUM_DUPLICATE_PAIRS):
        source, target = random.sample(assigned_rows, 2)
        assigned_rows.remove(source)
        assigned_rows.remove(target)

        assets.loc[target, "serial_number"] = assets.loc[source, "serial_number"]

        for row in [source, target]:
            answer_key.append({
                "asset_tag": assets.loc[row, "asset_tag"],
                "hostname": assets.loc[row, "hostname"],
                "issue_type": "duplicate_serial"
            })
    print(assets[assets["serial_number"].duplicated(keep=False)])
    return assets, edr, pd.DataFrame(answer_key)

    
    





if __name__ == "__main__":

    roster = generate_hr_roster()
    assets = generate_assets(roster)
    edr = generate_edr(assets)

    assets, edr, answer_key = plant_issues(roster, assets, edr)

    roster.to_csv("data/hr_roster.csv", index=False)
    assets.to_csv("data/assets.csv", index=False)
    edr.to_csv("data/edr_devices.csv", index=False)
    answer_key.to_csv("data/answer_key.csv", index=False)

    print(f"Saved {len(roster)} employees")
    print(f"Saved {len(assets)} assets")
    print(f"Saved {len(edr)} EDR devices")
    print(f"Saved {len(answer_key)} planted issues")







