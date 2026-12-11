# Task 8 Manual Review Table

| Review item | Evidence | Verdict | Student decision |
|---|---|---|---|
| Target | JTL URLs are HTTPS www.rokomari.com | Live traffic; confirmed | Accepted |
| User/load | 1 virtual user, 1-second ramp-up, 3 loops | Low-volume smoke evidence | Accepted |
| Results | 9 HTTP 200 responses, 0 recorded errors | Verified from JTL and dashboard | Accepted |
| Percentiles | p50/p95/p99 calculated from 9 samples | Descriptive only | Accepted |
| Capacity | No server monitoring or concurrent workload | Not established | Rejected |
| Local mock | run_03 used 127.0.0.1:8080 | Script-validation evidence only | Accepted |
| Authorization | No written authorization is preserved | Not established | Require authorization before any repeat live run |