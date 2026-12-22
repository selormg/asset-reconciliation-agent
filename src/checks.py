import pandas as pd

def load_data():
    roster = pd.read_csv("data/hr_roster.csv")
    assets = pd.read_csv("data/assets.csv")
    edr = pd.read_csv("data/edr_devices.csv")
    return roster, assets, edr

def find_orphaned(roster, assets):
    terminated_ids = roster[roster["status"] == "terminated"]["employee_id"].tolist()
    orphaned = assets[assets["assigned_to"].isin(terminated_ids)]
    return orphaned

if __name__ == "__main__":
    roster , assets, edr = load_data()
    print(find_orphaned(roster, assets))