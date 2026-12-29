# Device Risk Report: 2026-12-15

## 1. Executive Summary
Overall risk is high: 11 of 23 findings are Critical. The most urgent issue is that three laptops assigned to former employees were still online after those employees left, including **ACME-LT-00246**, seen 69 days after David Guzman's termination. Security also cannot see four assigned laptops, and three devices seen by security are missing from the inventory.

## 2. Summary Counts

| Issue Type | What It Means | Priority | Count |
|---|---|---|---|
| Orphaned | Assigned to someone who has left | Critical | 4 |
| Unprotected | Not visible to the security tool (EDR) | Critical | 4 |
| Shadow | Seen by EDR but not in the inventory | Critical | 3 |
| Stale | No check-in for over 30 days | High | 4 |
| Unhealthy sensor | Security software is outdated or offline | High | 4 |
| Duplicate serial | Two records share a serial number | Medium | 4 |
| **Total** | | | **23** |

## 3. Prioritized Findings

| Priority | Hostname | Issue Type | Why It Matters | Recommended Action |
|---|---|---|---|---|
| Critical | ACME-LT-00246 | Orphaned | David Guzman left 10-04. Last seen 12-12, **69 days later**. | Lock or isolate, check sign-ins, recover |
| Critical | ACME-LT-00201 | Orphaned | Holly Wood left 07-28. Last seen 12-04, **129 days later**. | Lock or isolate, check sign-ins, recover |
| Critical | ACME-LT-00236 | Orphaned | Keith Sullivan left 11-26. Last seen 12-12, **16 days later**. | Lock or isolate, check sign-ins, recover |
| Critical | DESKTOP-404OISK | Shadow | No asset record or known owner. Seen 12-12. | Identify it; isolate if not approved |
| Critical | ACME-LT-00040 | Unprotected | James Brown (IT). Checked in 12-14 with no EDR record. | Install or repair EDR |
| Critical | DESKTOP-978GHKH | Shadow | No asset record or known owner. Seen 12-07. | Identify it; isolate if not approved |
| Critical | DESKTOP-772FKBY | Shadow | No asset record or known owner. Seen 12-06. | Identify it; isolate if not approved |
| Critical | ACME-LT-00299 | Unprotected | Justin Lowery (Physical Security). Checked in 12-04; no EDR record. | Install or repair EDR |
| Critical | ACME-LT-00183 | Unprotected | Whitney Peters (Finance). Checked in 12-02; no EDR record. | Install or repair EDR |
| Critical | ACME-LT-00159 | Unprotected | Matthew Mejia (Finance). Checked in 12-01; no EDR record. | Install or repair EDR |
| Critical | ACME-LT-00122 | Orphaned | Sandra Kelley left 12-09. Last seen that same day, with no later activity. | Confirm account is disabled; recover |
| High | ACME-LT-00271 | Stale | Brian Cox (Finance). Silent **85 days**, since 09-21. | Confirm he has it; lock if lost |
| High | ACME-LT-00032 | Stale | Kimberly Ball (Physical Security). Silent 68 days, since 10-08. | Confirm she has it; lock if lost |
| High | ACME-LT-00106 | Stale | Brenda Snyder (Physical Security). Silent 68 days, since 10-08. | Confirm she has it; lock if lost |
| High | ACME-LT-00169 | Unhealthy sensor | Lisa Ball (Testing). Sensor **offline**; last seen 12-11. | Restart or reinstall sensor |
| High | ACME-LT-00267 | Unhealthy sensor | Michael Stafford (Research). Sensor **offline**; last seen 12-14. | Restart or reinstall sensor |
| High | ACME-LT-00273 | Stale | Scott Cole (Finance). Silent 47 days, since 10-29. | Confirm he has it; lock if lost |
| High | ACME-LT-00033 | Unhealthy sensor | Jacob Tran (Finance). Old version 6.9.0 (others checked run 7.14.2); last seen 12-03. | Update software |
| High | ACME-LT-00143 | Unhealthy sensor | Whitney Peters (Finance). Old version 6.9.0; last seen 12-14. | Update software |
| Medium | ACME-LT-00022 | Duplicate serial | Matthew Mejia. Shares serial 6XC99727IEW with 00053. | Check the physical serial; fix record |
| Medium | ACME-LT-00053 | Duplicate serial | Dana Kennedy. Shares serial 6XC99727IEW with 00022. | Check the physical serial; fix record |
| Medium | ACME-LT-00158 | Duplicate serial | Katie Gonzalez. Shares serial 6XC58202MRY with 00252. | Check the physical serial; fix record |
| Medium | ACME-LT-00252 | Duplicate serial | Mackenzie Rogers. Shares serial 6XC58202MRY with 00158. | Check the physical serial; fix record |

*All dates are in 2026. A "last seen" date shows the device was online, not who was using it.*

## 4. Recommended Next Steps
1. **Today:** Lock or isolate ACME-LT-00246, 00201 and 00236. Confirm all four former employees' accounts are disabled and review sign-ins since they left.
2. **Today:** Trace the three unknown desktops, and isolate any that are not approved.
3. **This week:** Restore security coverage on the four unprotected laptops and two offline sensors, and update the two old versions.
4. **This week:** Get the four owners of stale laptops to confirm they have them. Treat any that can't be found as lost.
5. **This week:** Fix the two duplicate serial numbers, and review why departures are not leading to laptop recovery.

**Awaiting your approval:** 23 ticket drafts (one per finding) and 14 email drafts. None have been sent or added to the ticket queue, so approve the orphaned and shadow drafts first.