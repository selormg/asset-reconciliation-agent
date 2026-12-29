# Device Risk Report

## 1. Executive Summary

Overall risk is **high**: 11 of 23 findings are Critical, involving devices that may be in the wrong hands or that security cannot properly see or account for. The most urgent issue is the **4 laptops still assigned to terminated employees**, which should be tracked down and secured first. Another 8 findings are High and 4 are Medium.

## 2. Summary Counts

| Issue Type | What It Means | Priority | Count |
|---|---|---|---|
| orphaned | Laptop still assigned to a terminated employee | Critical | 4 |
| shadow | Device in the security tool (EDR) but not in the asset inventory | Critical | 3 |
| unprotected | Assigned laptop missing from the security tool (EDR) | Critical | 4 |
| stale | Assigned laptop has not checked in for more than 30 days | High | 4 |
| unhealthy_sensor | Security software is outdated or not reporting as healthy | High | 4 |
| duplicate_serial | Two asset records share one serial number | Medium | 4 |
| **Total** | | | **23** |

## 3. Prioritized Findings

| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | ACME-LT-00122 | orphaned | A former employee may still have it | Confirm location, lock and recover |
| Critical | ACME-LT-00201 | orphaned | A former employee may still have it | Confirm location, lock and recover |
| Critical | ACME-LT-00236 | orphaned | A former employee may still have it | Confirm location, lock and recover |
| Critical | ACME-LT-00246 | orphaned | A former employee may still have it | Confirm location, lock and recover |
| Critical | DESKTOP-772FKBY | shadow | Not in inventory, so ownership is unverified | Identify owner; add to inventory or isolate |
| Critical | DESKTOP-404OISK | shadow | Not in inventory, so ownership is unverified | Identify owner; add to inventory or isolate |
| Critical | DESKTOP-978GHKH | shadow | Not in inventory, so ownership is unverified | Identify owner; add to inventory or isolate |
| Critical | ACME-LT-00040 | unprotected | Security cannot see threats on it | Contact user; install or repair EDR |
| Critical | ACME-LT-00159 | unprotected | Security cannot see threats on it | Contact user; install or repair EDR |
| Critical | ACME-LT-00183 | unprotected | Security cannot see threats on it | Contact user; install or repair EDR |
| Critical | ACME-LT-00299 | unprotected | Security cannot see threats on it | Contact user; install or repair EDR |
| High | ACME-LT-00032 | stale | May be lost or unused | Confirm with user that they have it |
| High | ACME-LT-00106 | stale | May be lost or unused | Confirm with user that they have it |
| High | ACME-LT-00271 | stale | May be lost or unused | Confirm with user that they have it |
| High | ACME-LT-00273 | stale | May be lost or unused | Confirm with user that they have it |
| High | ACME-LT-00033 | unhealthy_sensor | Threats may be missed | Update or repair EDR and check status |
| High | ACME-LT-00143 | unhealthy_sensor | Threats may be missed | Update or repair EDR and check status |
| High | ACME-LT-00169 | unhealthy_sensor | Threats may be missed | Update or repair EDR and check status |
| High | ACME-LT-00267 | unhealthy_sensor | Threats may be missed | Update or repair EDR and check status |
| Medium | ACME-LT-00022 | duplicate_serial | Inventory may be wrong | Check physical serial and correct records |
| Medium | ACME-LT-00053 | duplicate_serial | Inventory may be wrong | Check physical serial and correct records |
| Medium | ACME-LT-00158 | duplicate_serial | Inventory may be wrong | Check physical serial and correct records |
| Medium | ACME-LT-00252 | duplicate_serial | Inventory may be wrong | Check physical serial and correct records |

## 4. Recommended Next Steps

1. **Secure the 4 orphaned laptops.** Work with HR and IT to locate and recover them, lock them remotely where possible, and confirm the former employees' access is disabled.
2. **Identify the 3 shadow devices.** Find out who is using them. Isolate any that cannot be confirmed as company-approved.
3. **Restore security coverage on the 4 unprotected laptops.** Install or repair EDR and confirm each one appears in the console. If a laptop cannot be located, escalate it as potentially lost.
4. **Follow up on the 8 stale and unhealthy devices.** Confirm who has each stale laptop and repair the unhealthy security software.
5. **Clean up the inventory.** Correct the duplicate serial records and add any approved shadow devices.