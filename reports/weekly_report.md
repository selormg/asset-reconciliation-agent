# Device Risk Report

## 1. Executive Summary

Overall risk is **high**: 11 of 23 findings are Critical, meaning the devices may be in the wrong hands, unprotected, or missing from our inventory. The most urgent issue is **4 laptops still assigned to terminated employees**, which should be located and secured first. Another 8 findings are High and 4 are Medium.

## 2. Summary Counts

| Issue Type | What It Means | Priority | Count |
|---|---|---|---|
| Orphaned | Laptop still assigned to a terminated employee | Critical | 4 |
| Unprotected | Assigned laptop missing from our security tool (EDR) | Critical | 4 |
| Shadow | Device in the security tool but not in the inventory | Critical | 3 |
| Stale | Assigned laptop has not checked in for more than 30 days | High | 4 |
| Unhealthy sensor | Security software is outdated or not reporting healthy | High | 4 |
| Duplicate serial | Asset records that share a serial number | Medium | 4 |
| **Total** | | | **23** |

## 3. Prioritized Findings

| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | CDC-LT-00122 | Orphaned | A former employee may still have it | Confirm location, lock it, and recover it |
| Critical | CDC-LT-00201 | Orphaned | A former employee may still have it | Confirm location, lock it, and recover it |
| Critical | CDC-LT-00236 | Orphaned | A former employee may still have it | Confirm location, lock it, and recover it |
| Critical | CDC-LT-00246 | Orphaned | A former employee may still have it | Confirm location, lock it, and recover it |
| Critical | CDC-LT-00040 | Unprotected | Security cannot see threats on it | Install or repair EDR and confirm it reports |
| Critical | CDC-LT-00159 | Unprotected | Security cannot see threats on it | Install or repair EDR and confirm it reports |
| Critical | CDC-LT-00183 | Unprotected | Security cannot see threats on it | Install or repair EDR and confirm it reports |
| Critical | CDC-LT-00299 | Unprotected | Security cannot see threats on it | Install or repair EDR and confirm it reports |
| Critical | DESKTOP-772FKBY | Shadow | Not in inventory, so it may be unapproved | Identify owner; add to inventory or isolate |
| Critical | DESKTOP-404OISK | Shadow | Not in inventory, so it may be unapproved | Identify owner; add to inventory or isolate |
| Critical | DESKTOP-978GHKH | Shadow | Not in inventory, so it may be unapproved | Identify owner; add to inventory or isolate |
| High | CDC-LT-00032 | Stale | May be lost or unused | Contact assigned user and confirm location |
| High | CDC-LT-00106 | Stale | May be lost or unused | Contact assigned user and confirm location |
| High | CDC-LT-00271 | Stale | May be lost or unused | Contact assigned user and confirm location |
| High | CDC-LT-00273 | Stale | May be lost or unused | Contact assigned user and confirm location |
| High | CDC-LT-00033 | Unhealthy sensor | Threats may be missed | Update or repair security software |
| High | CDC-LT-00143 | Unhealthy sensor | Threats may be missed | Update or repair security software |
| High | CDC-LT-00169 | Unhealthy sensor | Threats may be missed | Update or repair security software |
| High | CDC-LT-00267 | Unhealthy sensor | Threats may be missed | Update or repair security software |
| Medium | CDC-LT-00022 | Duplicate serial | Inventory may be wrong | Check the physical serial number and correct the record |
| Medium | CDC-LT-00053 | Duplicate serial | Inventory may be wrong | Check the physical serial number and correct the record |
| Medium | CDC-LT-00158 | Duplicate serial | Inventory may be wrong | Check the physical serial number and correct the record |
| Medium | CDC-LT-00252 | Duplicate serial | Inventory may be wrong | Check the physical serial number and correct the record |

## 4. Recommended Next Steps

1. **Secure the 4 orphaned laptops.** Work with HR and IT to confirm the former employees' access is disabled, lock the laptops, and arrange their return.
2. **Restore visibility on the 4 unprotected laptops.** Install or repair EDR, and limit their network access if this cannot be done promptly.
3. **Investigate the 3 shadow devices.** Find out who is using them. Isolate any that cannot be confirmed as company-approved.
4. **Follow up on the 8 stale and unhealthy devices.** Contact users, repair security software, and treat any laptop that cannot be found as lost.
5. **Clean up the inventory.** Correct the duplicate serial records and add any approved shadow devices.