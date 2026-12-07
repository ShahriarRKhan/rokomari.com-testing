# ST421 Task 8 - JMeter Load Test Script and Results

**Course:** ST421 - Testing with Generative AI
**University:** Daffodil International University
**Target system:** Rokomari.com
**Testing tool:** Apache JMeter
**Report date:** 2026-12-07

## 1. Introduction

This report documents the Task 8 JMeter script, local mock validation, raw evidence, manual review, and AI-result verification.

The project did not obtain written authorization to load-test Rokomari.com. Therefore, no production load test was attempted.

## 2. Testing objective

Primary achieved objective:

- Validate JMX structure and JMeter CLI compatibility.
- Validate loopback HTTP requests, assertions, timers, JTL output, logs, and HTML dashboard generation.

Unachieved objective:

- Measure Rokomari public-site response time or capacity.

The result is JMeter-script validation evidence, not Rokomari performance evidence.

## 3. AUT overview

The application under test described in the assignment is Rokomari.com, a Bangladeshi e-commerce platform.

The actual run target was:

- Local Python HTTP mock
- `127.0.0.1:8080`

No Rokomari page, API, CDN, or third-party service was contacted by Run 03.

## 4. Scope and exclusions

Included:

- Local mock homepage GET
- Local mock search GET
- JMeter CLI validation
- JTL and dashboard validation

Excluded:

- Rokomari production load testing
- Login, registration, OTP, cart, checkout, payment, and order traffic
- Third-party services
- Stress, spike, soak, and endurance tests
- Endpoint crawling or private API discovery

## 5. Production safety and authorization status

**NOT AUTHORIZED — DO NOT EXECUTE**

No written Rokomari authorization document, scope, contact, rate limit, date window, or stop threshold was found in the repository.

The Task 7 document also directs execution to staging or a self-hosted replica and prohibits live Rokomari load without written permission.

Existing repository safety documentation blocks authentication, mutation, payment, cart, and high-volume traffic.

## 6. Environment and tools

- OS: Microsoft Windows 11 Pro, version/build 26300
- CPU: 13th Gen Intel Core i3-1315U
- Logical processors: 8
- RAM: 7.75 GB
- Free disk: C 35.40 GB, D 99.86 GB, E 196.48 GB
- Java: Oracle JDK 27 build `27+35-2325`
- JMeter: Apache JMeter 5.6.3
- JMeter executable: `C:\Program Files\apache-jmeter-5.6.3\bin\jmeter.bat`
- VS Code: 1.149.0
- VS Code JMeter extension: `emanuelrico.jmeter-vscode-visualizer` 0.1.1

The VS Code extension was inspected and could offer visual editing and execution integration, but Run 03 was executed by the official JMeter CLI.

## 7. VS Code JMeter extension details

- Name: JMeter Script Visualizer
- Publisher: `emanuelrico`
- Version: 0.1.1
- Workspace setting: `jmeter.jmeterPath=C:\Program Files\apache-jmeter-5.6.3\bin\jmeter.bat`
- Capabilities observed: `.jmx` visual editor, element editing, JMeter CLI execution, JTL visualization
- Limitation: third-party UI does not replace official JMeter 5.6.3 CLI validation

## 8. Workload model and assumptions

The actual run was a 1-user local-mock smoke validation:

| Parameter | Run 03 value | Status |
|---|---:|---|
| Environment | `LOCAL_MOCK` | VERIFIED |
| Virtual users | 1 | PROPOSED / actual |
| Ramp-up | 1 second | PROPOSED / actual |
| Loop count | 1 | PROPOSED / actual |
| Think time | 1,000 ms | PROPOSED / actual |
| Requests | 2 | Actual |
| HTTP methods | GET | Actual |
| Target | `127.0.0.1:8080` | VERIFIED |

The numeric local-mock values are not Rokomari traffic estimates.

## 9. Exact AI prompt used

The exact Task 8 master prompt is preserved in the supplied conversation attachment named `Pasted text #1`, described as the master prompt. It is not silently rewritten in this report.

**Original prompt provenance:** The prompt file/source is the attached pasted master prompt supplied for this task.

**Historical prompt warning:** There was no repository copy of a separate earlier JMX-generation prompt. Therefore no earlier, unknown prompt is reconstructed or represented as historical fact.

This report also documents the original Task 7 DOCX as separate planning evidence.

## 10. JMeter test-plan design

The test plan is:

- `tests/performance/rokomari_public_readonly_test.jmx`

It includes:

- Parameterized Test Plan variables
- HTTP Header Manager
- HTTP Cookie Manager
- HTTP Request Defaults
- 1-user Thread Group
- BeanShell environment and authorization guard
- Two read-only GET samplers
- Constant timers
- Mock response assertions

The local mock is:

- `tests/performance/local_mock_server.py`

## 11. Actual JMeter script overview

The script defaults to `LOCAL_MOCK`, `127.0.0.1:8080`, and HTTP GET requests.

The guard:

- Restricts local mock execution to loopback hosts.
- Requires explicit confirmation and a record marker for staging or production.
- Requires a Rokomari host for production.
- Blocks production activation by URL-only substitution.

The guard itself is not evidence of a real external authorization document.

## 12. Manual review table

The complete 20-dimension review is in [manual_review_table.md](manual_review_table.md).

Every student decision is currently `Pending student review`; no fabricated agreement or rejection was added.

The one evidence-based implementation correction was replacing JSR223/Groovy with BeanShell after the Java 27/JMeter 5.6.3 class-version failure.

## 13. Script validation

The exact validation report is [script_validation.md](script_validation.md).

Validation outcomes:

- JMX XML parsing succeeded.
- JMeter loaded the JMX successfully.
- Local mock responded successfully.
- JTL was generated.
- JMeter log was generated.
- Official JMeter HTML dashboard was generated.
- Run 01 argument failure and Run 02 Groovy compatibility failure were preserved separately.

## 14. Execution conditions

Run 03 was the successful local-mock run:

- 1 virtual user
- 1-second ramp
- 1 loop
- 1,000 ms think time
- 30-second scheduler setting
- Official JMeter CLI
- JMX execution
- No Rokomari host

## 15. Raw run results

Run 03 raw evidence:

- JTL: [results.jtl](../../evidence/task8/run_03/results.jtl)
- JMeter log: [jmeter.log](../../evidence/task8/run_03/jmeter.log)
- Dashboard: [dashboard](../../evidence/task8/run_03/dashboard)
- Metadata: [run_metadata.md](../../evidence/task8/run_03/run_metadata.md)

| Sampler | HTTP | Elapsed ms | Latency ms | Success |
|---|---:|---:|---:|---|
| Mock Homepage GET | 200 | 34 | 30 | true |
| Mock Public Search GET | 200 | 3 | 3 | true |

## 16. p50 / p95 / p99 latency

JMeter dashboard total values:

| Metric | Run 03 |
|---|---:|
| p50 / median | 18.5 ms |
| p95 | 34.0 ms |
| p99 | 34.0 ms |

The dataset is only 2 requests. These percentile values are mock-only and unreliable for generalization.

## 17. Throughput and error analysis

JMeter dashboard throughput:

- 1.912 requests/s for the local mock total

Error result:

- Total samples: 2
- Failed samples: 0
- Error rate: 0.00%
- HTTP 4xx/5xx: none
- Connection/timeout/DNS/TLS/assertion failures: none

The JMeter CLI summary reported 0.9/s while the dashboard computed 1.912/s. The dashboard result was derived from JTL timing and is described in [run_results_analysis.md](run_results_analysis.md). It is not a Rokomari throughput result.

## 18. AI interpretation

The full new interpretation is in [ai_interpretation_and_corrected_conclusion.md](ai_interpretation_and_corrected_conclusion.md).

**Original AI interpretation unavailable.**

**New AI-assisted interpretation generated for this analysis — not the original historical interpretation.**

## 19. AI claim verification

Verified:

- JMX loads and sends mock HTTP requests.
- JTL and dashboard are generated.
- 0 mock errors occurred.

Rejected or unsupported:

- Rokomari capacity claims
- Rokomari readiness claims
- Rokomari bottleneck claims
- Rokomari latency claims
- Peak-load behavior claims

## 20. Student's corrected conclusion

Run 03 tested a local loopback mock with 1 virtual user and 2 GET requests.

It demonstrates JMeter script syntax, parameter substitution, local HTTP execution, assertion handling, JTL generation, and dashboard generation.

It does not demonstrate Rokomari performance. A 2-request laptop run is too small for percentile reliability or load conclusions. No server-side monitoring was available. Successful HTTP responses establish mock response behavior only, not end-to-end Rokomari business correctness.

The original Rokomari load-testing objective was not achieved because no written authorization was found.

## 21. Limitations

- No production authorization
- No approved staging environment
- No Rokomari raw JTL
- 1 virtual user and 2 samples
- No server-side monitoring
- No CPU/RAM/network load-generator sampling
- JMeter elapsed time is client-side timing
- Java 27 required a Groovy compatibility correction
- The BeanShell guard is a script safeguard, not authorization evidence

## 22. Lessons learned

- Preserve failed setup evidence in separate run directories.
- Quoting JMeter property arguments matters on Windows.
- Java 27 compatibility should be tested before relying on JSR223 Groovy.
- JTL and dashboard evidence must be labeled by target environment.
- A short local run should be reported as script validation only.
- Production authorization must be independently verified before URL switching.

## 23. References

- Apache JMeter 5.6.3 installation
- JMeter JTL and HTML dashboard files in `evidence/task8/run_03`
- `task-7-load-test-profiling.docx`
- Existing repository production-safety documentation
- `Copilot_Instructions_ST421_Report.md`

## 24. Appendix: evidence inventory

| Artifact | Status | Purpose |
|---|---|---|
| [project_environment_inspection.md](project_environment_inspection.md) | Created | Phase 1 inspection |
| [performance_test_strategy.md](performance_test_strategy.md) | Created | Phase 2 strategy |
| [jmeter_script_design.md](jmeter_script_design.md) | Created | Phase 3 design |
| [rokomari_public_readonly_test.jmx](../../tests/performance/rokomari_public_readonly_test.jmx) | Created | JMeter test plan |
| [local_mock_server.py](../../tests/performance/local_mock_server.py) | Created | Local validation mock |
| [script_validation.md](script_validation.md) | Created | Phase 4 validation |
| [run_01](../../evidence/task8/run_01) | Preserved failure evidence | Quoted/argument setup failure |
| [run_02](../../evidence/task8/run_02) | Preserved failure evidence | Groovy/Java compatibility failure |
| [run_03](../../evidence/task8/run_03) | Preserved success evidence | Local mock JMeter run |
| [run_results_analysis.md](run_results_analysis.md) | Created | Phase 6 metrics |
| [manual_review_table.md](manual_review_table.md) | Created | 20-dimension review |
| [ai_interpretation_and_corrected_conclusion.md](ai_interpretation_and_corrected_conclusion.md) | Created | AI claim verification |

## Quality audit

- [x] Project inspected
- [x] JMeter and Java versions recorded
- [x] VS Code JMeter extension identified
- [x] Production authorization status documented
- [x] Rekomari production execution blocked
- [x] Workload assumptions documented
- [x] JMX created and parsed
- [x] Local mock validation completed
- [x] Raw JTL preserved
- [x] JMeter log preserved
- [x] Dashboard generated
- [x] p50/p95/p99 recorded with actual mock evidence
- [x] Throughput and errors recorded
- [x] Manual review separated AI and pending student decisions
- [x] Historical AI interpretation marked unavailable
- [x] New interpretation labeled
- [x] Unsupported claims rejected
- [x] Corrected conclusion separated
- [x] Local mock not presented as Rokomari capacity evidence
