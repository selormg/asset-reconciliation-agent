# Device Risk Report
**Report date:** 2026-12-15

## 1. Executive Summary
Overall risk is **high**: 11 of 23 findings are Critical, involving laptops assigned to people who have left, laptops security cannot see, and devices missing from the inventory. The most urgent issue is three laptops that connected **after** their assigned employee was terminated, especially CDC-LT-00201 (129 days after) and CDC-LT-00246 (69 days after). The records do not show who was using them, so treat them as possibly in the wrong hands.

## 2. Summary Counts

| Issue Type | What It Means | Findings | Priority |
|---|---|---|---|
| Orphaned | Laptop still assigned to a terminated employee | 4 | Critical |
| Unprotected | Assigned laptop missing from the security monitoring tool (EDR) | 4 | Critical |
| Shadow | Device in EDR but not in the inventory | 3 | Critical |
| Stale | No check-in for more than 30 days | 4 | High |
| Unhealthy sensor | Security software is outdated or offline | 4 | High |
| Duplicate serial | Two asset records share one serial number | 4 (2 pairs) | Medium |
| **Total** | | **23** | 11 Critical, 8 High, 4 Medium |

## 3. Prioritized Findings
Highest risk is listed first.

| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | CDC-LT-00201 | Orphaned | Holly Wood (Physical Security) was terminated 2026-07-28. Laptop checked in 2026-12-04, **129 days later**. | Lock or isolate now, confirm who has it, recover it, and review account activity. |
| Critical | CDC-LT-00246 | Orphaned | David Guzman (Testing) was terminated 2026-10-04. Checked in 2026-12-12, **69 days later** and 3 days ago. | Same as above. |
| Critical | CDC-LT-00236 | Orphaned | Keith Sullivan (Research) was terminated 2026-11-26. Checked in 2026-12-12, **16 days later** and 3 days ago. | Same as above. |
| Critical | CDC-LT-00040 | Unprotected | Assigned to James Brown (IT, active). Checked in yesterday (2026-12-14) but has no EDR record, so it is in use without security visibility. | Install EDR today and scan. |
| Critical | CDC-LT-00183 | Unprotected | Assigned to Whitney Peters (Finance, active). No EDR record; last check-in 2026-12-02 (13 days ago). | Contact user, install EDR, and scan. |
| Critical | CDC-LT-00159 | Unprotected | Assigned to Matthew Mejia (Finance, active). No EDR record; last check-in 2026-12-01 (14 days ago). | Contact user, install EDR, and scan. |
| Critical | CDC-LT-00299 | Unprotected | Assigned to Justin Lowery (Physical Security, active). No EDR record; last check-in 2026-12-04 (11 days ago). | Contact user, install EDR, and scan. |
| Critical | CDC-LT-00122 | Orphaned | Sandra Kelley (IT) was terminated 2026-12-09, the same day as the last check-in. No later activity is recorded. | Confirm it was returned. If not, lock and recover it. |
| Critical | DESKTOP-404OISK | Shadow | Not in inventory, so no recorded owner. Seen 2026-12-12 (3 days ago); sensor healthy, version 7.14.2. | Identify owner. Add to inventory, or isolate if unauthorized. |
| Critical | DESKTOP-978GHKH | Shadow | Not in inventory. Seen 2026-12-07 (8 days ago); sensor healthy, 7.14.2. | Same as above. |
| Critical | DESKTOP-772FKBY | Shadow | Not in inventory. Seen 2026-12-06 (9 days ago); sensor healthy, 7.14.2. | Same as above. |
| High | CDC-LT-00271 | Stale | Brian Cox DVM (Finance, active). No check-in since 2026-09-21 (**85 days**). May be lost. | Confirm with user that they have it; lock if not found. |
| High | CDC-LT-00032 | Stale | Kimberly Ball (Physical Security, active). No check-in since 2026-10-08 (68 days). | Same as above. |
| High | CDC-LT-00106 | Stale | Brenda Snyder PhD (Physical Security, active). No check-in since 2026-10-08 (68 days). | Same as above. |
| High | CDC-LT-00267 | Unhealthy sensor | Michael Stafford (Research, active). Sensor **offline**, although the laptop checked in 2026-12-14. | Restart or reinstall the sensor and scan. |
| High | CDC-LT-00169 | Unhealthy sensor | Lisa Ball (Testing, active). Sensor **offline**; last seen 2026-12-11. | Same as above. |
| High | CDC-LT-00273 | Stale | Scott Cole (Finance, active). No check-in since 2026-10-29 (47 days). | Confirm with user that they have it; lock if not found. |
| High | CDC-LT-00033 | Unhealthy sensor | Jacob Tran (Finance, active). Old agent **6.9.0** (others checked show 7.14.2); last seen 2026-12-03. Status reads "healthy". | Update the agent. |
| High | CDC-LT-00143 | Unhealthy sensor | Whitney Peters (Finance, active). Old agent **6.9.0**; last seen 2026-12-14. Same user as unprotected CDC-LT-00183. | Update the agent while fixing CDC-LT-00183. |
| Medium | CDC-LT-00022 | Duplicate serial | Shares serial 6XC99727IEW with CDC-LT-00053. Assigned to Matthew Mejia (Finance). | Check the physical serial and correct the wrong record. |
| Medium | CDC-LT-00053 | Duplicate serial | Shares serial 6XC99727IEW with CDC-LT-00022. Assigned to Dana Kennedy (Physical Security). | Same as above. |
| Medium | CDC-LT-00158 | Duplicate serial | Shares serial 6XC58202MRY with CDC-LT-00252. Assigned to Katie Gonzalez (IT). | Check the physical serial and correct the wrong record. |
| Medium | CDC-LT-00252 | Duplicate serial | Shares serial 6XC58202MRY with CDC-LT-00158. Assigned to Mackenzie Rogers (IT). | Same as above. |

## 4. Recommended Next Steps
1. **Today:** Lock or isolate CDC-LT-00201, 00246 and 00236. Check that the three former employees' accounts are disabled, and review sign-ins since their termination dates. Involve HR, and Legal if needed.
2. **Today and tomorrow:** Install EDR on the four unprotected laptops, starting with CDC-LT-00040. Confirm the return of CDC-LT-00122.
3. **This week:** Trace the owners of the three shadow devices and isolate any that cannot be explained.
4. **This week:** Contact the users of the four stale laptops, repair the two offline sensors, and update the two old agents.
5. **This week:** Fix the two duplicate serial numbers, and review why offboarding did not recover or reassign the orphaned laptops.