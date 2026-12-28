from checks import load_data

roster, assets, edr = load_data()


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
    print(lookup_employee("E0004"))
    print(lookup_device("CDC-LT-00246"))
    print(lookup_device("DESKTOP-772FKBY"))