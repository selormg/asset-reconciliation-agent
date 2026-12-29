# Device Risk Report: 2026-12-15

## 1. Executive Summary

Overall risk is **high**, with 11 of 23 findings rated Critical. The most urgent issue is three laptops assigned to former employees that were still active after those employees left, including **CDC-LT-00201**, active 129 days after Holly Wood's termination. Four assigned laptops are also missing from our security monitoring tool (EDR).

## 2. Summary Counts

| Issue Type | Meaning | Priority | Count |
|---|---|---|---|
| Orphaned | Still assigned to a former employee | Critical | 4 |
| Unprotected | Assigned but not in EDR | Critical | 4 |
| Shadow | In EDR but not in inventory | Critical | 3 |
| Stale | No check-in for more than 30 days | High | 4 |
| Unhealthy sensor | Security software offline or outdated | High | 4 |
| Duplicate serial | Two records share a serial number | Medium | 4 |
| **Total** | | | **23** |

## 3. Prioritized Findings

| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | CDC-LT-00201 | Orphaned | Holly Wood left 07-28. Active 12-04, **129 days later**. | Consider remote lock; recover |
| Critical | CDC-LT-00246 | Orphaned | David Guzman left 10-04. Active 12-12, **69 days later**. | Consider remote lock; recover |
| Critical | CDC-LT-00236 | Orphaned | Keith Sullivan left 11-26. Active 12-12, **16 days later**. | Consider remote lock; recover |
| Critical | CDC-LT-00040 | Unprotected | James Brown's laptop checked in 12-14 but has no EDR record. | Install EDR and scan |
| Critical | CDC-LT-00299 | Unprotected | Justin Lowery's laptop checked in 12-04; no EDR record. | Install EDR and scan |
| Critical | CDC-LT-00183 | Unprotected | Whitney Peters's laptop checked in 12-02; no EDR record. | Install EDR and scan |
| Critical | CDC-LT-00159 | Unprotected | Matthew Mejia's laptop checked in 12-01; no EDR record. | Install EDR and scan |
| Critical | DESKTOP-404OISK | Shadow | Not in inventory, no known owner. Seen 12-12. | Identify; isolate if not approved |
| Critical | DESKTOP-978GHKH | Shadow | Not in inventory, no known owner. Seen 12-07. | Identify; isolate if not approved |
| Critical | DESKTOP-772FKBY | Shadow | Not in inventory, no known owner. Seen 12-06. | Identify; isolate if not approved |
| Critical | CDC-LT-00122 | Orphaned | Sandra Kelley left 12-09. Last active that same day, with nothing later. | Confirm return or recover |
| High | CDC-LT-00169 | Unhealthy sensor | Lisa Ball's sensor is **offline**. Last seen 12-11. | Repair sensor |
| High | CDC-LT-00267 | Unhealthy sensor | Michael Stafford's sensor is **offline**. Last seen 12-14. | Repair sensor |
| High | CDC-LT-00271 | Stale | Brian Cox's laptop unseen for **85 days** (since 09-21). | Confirm possession |
| High | CDC-LT-00032 | Stale | Kimberly Ball's laptop unseen for 68 days (since 10-08). | Confirm possession |
| High | CDC-LT-00106 | Stale | Brenda Snyder's laptop unseen for 68 days (since 10-08). | Confirm possession |
| High | CDC-LT-00273 | Stale | Scott Cole's laptop unseen for 47 days (since 10-29). | Confirm possession |
| High | CDC-LT-00143 | Unhealthy sensor | Whitney Peters's laptop runs older version 6.9.0 (others checked run 7.14.2). Seen 12-14. | Update software |
| High | CDC-LT-00033 | Unhealthy sensor | Jacob Tran's laptop runs older version 6.9.0. Seen 12-03. | Update software |
| Medium | CDC-LT-00022 | Duplicate serial | Matthew Mejia's record shares serial 6XC99727IEW with 00053. | Check physical serial |
| Medium | CDC-LT-00053 | Duplicate serial | Dana Kennedy's record shares serial 6XC99727IEW with 00022. | Check physical serial |
| Medium | CDC-LT-00158 | Duplicate serial | Katie Gonzalez's record shares serial 6XC58202MRY with 00252. | Check physical serial |
| Medium | CDC-LT-00252 | Duplicate serial | Mackenzie Rogers's record shares serial 6XC58202MRY with 00158. | Check physical serial |

*All dates are 2026. Activity after a termination shows the laptop was in use or powered on and connected, but not who had it.*

## 4. Recommended Next Steps

1. **Today:** Investigate CDC-LT-00201, 00246 and 00236. Confirm the former employees' account access is disabled, and consider locking the laptops remotely. Recover 00122 if it has not been returned.
2. **Next:** Install EDR on the four unprotected laptops and scan them.
3. **Identify the three unknown desktops.** Add approved ones to inventory and isolate any that are not approved.
4. **Restore monitoring** on the two offline sensors and update the two older versions. Follow up with the four stale-laptop owners, and treat any unconfirmed laptop as lost.
5. **Fix the records** by checking the serial numbers on the four duplicate-serial laptops, and review why the termination process did not recover or reassign laptops.

**Awaiting your approval:** 23 tickets (one per finding) and 12 emails are saved as drafts. None have been sent or added to the queue.