import pandas as pd

TODAY = pd.Timestamp("2026-12-15")
STALE_DAYS = 30
CURRENT_AGENT_VERSION = "7.14.2"

def load_data():
    roster = pd.read_csv("data/hr_roster.csv")
    assets = pd.read_csv("data/assets.csv")
    edr = pd.read_csv("data/edr_devices.csv")
    return roster, assets, edr

def find_orphaned(roster, assets):
    terminated_ids = roster[roster["status"] == "terminated"]["employee_id"].tolist()
    orphaned = assets[assets["assigned_to"].isin(terminated_ids)]
    return orphaned

def find_unprotected(assets, edr):
    assigned = assets[assets["status"] == "assigned"]
    edr_hostnames = edr["hostname"].tolist()
    unprotected = assigned[~assigned["hostname"].isin(edr_hostnames)]
    return unprotected

def find_shadow(assets, edr):
    asset_hostname = assets["hostname"].tolist()
    shadow = edr[~edr["hostname"].isin(asset_hostname)]
    return shadow

def find_stale(assets):
    assigned = assets[assets["status"] == "assigned"]
    checkin_dates = pd.to_datetime(assigned["last_checkin"])
    cutoff = TODAY - pd.Timedelta(days=STALE_DAYS)
    stale = assigned [checkin_dates < cutoff]
    return stale

def find_unhealthy(edr):
    unhealthy = edr[(edr["agent_version"]!= CURRENT_AGENT_VERSION) | (edr["sensor_status"] != "healthy")]
    return unhealthy

def find_duplicate_serials(assets):
    duplicates = assets[assets["serial_number"].duplicated(keep=False)]
    return duplicates

def run_all_checks(roster, assets, edr):
    results = [
        find_orphaned(roster, assets).assign(issue_type="orphaned"),
        find_unprotected(assets, edr).assign(issue_type="unprotected"),
        find_shadow(assets, edr).assign(issue_type="shadow"),
        find_stale(assets).assign(issue_type="stale"),
        find_unhealthy(edr).assign(issue_type="unhealthy_sensor"),
        find_duplicate_serials(assets).assign(issue_type="duplicate_serial")
    ]
    findings = pd.concat(results, ignore_index=True)
    return findings[["hostname", "issue_type"]]

def score(findings, answer_key):
    total_expected = 0
    total_found = 0
    total_correct = 0

    for issue in answer_key["issue_type"].unique():
        expected= set(answer_key[answer_key["issue_type"] == issue] ["hostname"])
        found = set(findings[findings["issue_type"] == issue]["hostname"])
        correct = expected & found
        false_positives = found - expected

        print(f"{issue:<18} {len(correct)}/{len(expected)} found, {len(false_positives)} false positives")

        total_expected += len(expected)
        total_found += len(found)
        total_correct += len(correct)

    recall = total_correct / total_expected
    precision = total_correct / total_found
    print(f"TOTAL {total_correct}/{total_expected} recall {recall:.0%} precision {precision:.0%}")


if __name__ == "__main__":
    roster , assets, edr = load_data()
    findings = run_all_checks(roster, assets, edr)
    print(findings)
    print(f"Total findings: {len(findings)}")
    answer_key = pd.read_csv("data/answer_key.csv")
    score(findings, answer_key)