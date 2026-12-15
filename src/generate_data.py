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

if __name__ == "__main__":
    roster = generate_hr_roster()
    roster.to_csv("data/hr_roster.csv", index=False)
    print(f"Saved {len(roster)} employees")

