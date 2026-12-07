# Phase 7 - Manual Review Table

**Review status:** AI-generated initial review; genuine student decisions remain pending

The table separates script suggestions from student decisions. Statements in the “AI-generated content” column are recommendations made during this implementation, not historical AI comments.

| No. | Script component / AI suggestion | AI-generated content | Agree / Disagree / Modify | Student's reason | Evidence | Correction made |
|---:|---|---|---|---|---|---|
| 1 | Target URL and request paths | Default host `127.0.0.1:8080`, paths `/` and `/search`. | Pending student review | Not yet reviewed by student. | `rokomari_public_readonly_test.jmx`, `local_mock_server.py` | Mock-only paths were used; no Rokomari endpoint was claimed. |
| 2 | HTTP method selection | Use GET only. | Pending student review | Not yet reviewed by student. | JMX HTTP sampler names and methods. | No mutating methods were added. |
| 3 | Headers and content types | Add Accept, Accept-Language, and a Task 8 User-Agent; no secrets or personal headers. | Pending student review | Not yet reviewed by student. | JMX Header Manager. | Header list kept minimal. |
| 4 | Cookie and session management | Include a clear-per-iteration Cookie Manager and no personal cookie values. | Pending student review | Not yet reviewed by student. | JMX Cookie Manager. | No cookie values were hardcoded. |
| 5 | Test data validity | Use synthetic `Himu` search data and mock-specific response markers. | Pending student review | Not yet reviewed by student. | JMX UDV and mock server. | No personal or account data used. |
| 6 | Thread count and ramp-up | 1 virtual user, 1-second ramp-up. | Pending student review | Not yet reviewed by student. | Phase 2 strategy and run 03 metadata. | Variables remain parameterized. |
| 7 | Duration and loop configuration | 30-second scheduler and 1 loop. | Pending student review | Not yet reviewed by student. | JMX Thread Group and run 03 metadata. | Run 03 completed after one loop. |
| 8 | Think time and request pacing | 1,000 ms constant timer after each request. | Pending student review | Not yet reviewed by student. | JMX constant timers. | Timers were kept under the samplers. |
| 9 | Assertions | Assert HTTP 200 behavior and mock-specific body markers. | Pending student review | Not yet reviewed by student. | JMX response assertions and mock server. | Markers are clearly mock-specific. |
| 10 | Error handling | Preserve JTL and JMeter log; allow thread continuation on sample error. | Pending student review | Not yet reviewed by student. | JMX Thread Group and run evidence. | No silent success fallback was added. |
| 11 | Timer placement | Place the timer immediately under each sampler. | Pending student review | Not yet reviewed by student. | JMX XML structure. | No timer was placed at the Thread Group level. |
| 12 | Throughput interpretation | Report JMeter throughput only for the local mock and do not convert it to Rokomari capacity. | Pending student review | Not yet reviewed by student. | Run 03 dashboard and run analysis. | Mock-only labels retained. |
| 13 | Percentile calculation | Use JMeter dashboard median and pct2/pct3 as p50/p95/p99; note n=2. | Pending student review | Not yet reviewed by student. | Raw JTL and `statistics.json`. | No Rokomari percentile claim added. |
| 14 | Environment separation | Separate `LOCAL_MOCK`, `AUTHORIZED_STAGING`, and `AUTHORIZED_PRODUCTION`. | Pending student review | Not yet reviewed by student. | JMX variables and guard. | Production remains disabled by default. |
| 15 | Production safety | Block unauthorized Rokomari execution and loopback escape. | Pending student review | Not yet reviewed by student. | BeanShell guard and repository safety policy. | Authorization guard and mock host restriction added. |
| 16 | Result-file configuration | Use separate run directories and CLI `-l` / `-j` options. | Pending student review | Not yet reviewed by student. | Run 01-03 directories and JTL/log files. | Failed runs were not overwritten. |
| 17 | JMeter compatibility | Use JMeter 5.6.3 components and official CLI. | Pending student review | Not yet reviewed by student. | JMX parse and successful run 03. | JSR223/Groovy was removed due Java 27 incompatibility. |
| 18 | Resource consumption | Record only load-generator environment facts; do not infer server saturation. | Pending student review | Not yet reviewed by student. | Phase 1 and run 03 metadata. | CPU/RAM utilization was not fabricated. |
| 19 | Reproducibility | Preserve exact commands, versions, variables, JTL, logs, and dashboard. | Pending student review | Not yet reviewed by student. | Script-validation document and evidence folder. | No evidence was rewritten. |
| 20 | Documentation accuracy | Distinguish mock data, failures, and any future authorized staging or production evidence. | Pending student review | Not yet reviewed by student. | Phase 1-6 documents. | Mock-only language used consistently. |

## Initial AI review disposition

No row is marked `Agree`, `Disagree`, or `Modify` as a student decision because the genuine student review is not present in the conversation.

The script has one evidence-based implementation correction:

- JSR223/Groovy was replaced by BeanShell due to actual Java 27/JMeter 5.6.3 incompatibility.

All other content remains **Pending student review**.
