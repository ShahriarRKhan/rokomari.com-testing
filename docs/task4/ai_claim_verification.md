# AI claim verification

Verification used JUnit, per-test JSON, console logs, screenshots, the current feature and step/page code, and historical artifacts. No additional test execution was performed.

| Claim ID | Test ID | Evidence examined | Verification method | Status | Confidence | Student verification |
|---|---|---|---|---|---|---|
| AI-001 | SRCH-10 | CURR-003, CURR-004, HIST-002 | Compare SRCH-10 JSON/JUnit outcomes and captured response metadata across both fresh runs. | DISPROVED | MEDIUM | STUDENT AGREES: the 503 claim is disproved |
| AI-002 | FIL-15 | CURR-001, CURR-002, CURR-004 | Compare JUnit per-test durations and run-summary durations. | CONFIRMED | HIGH | STUDENT AGREES: the FIL-15 timing claim is confirmed |
| AI-003 | SRCH-10 | HIST-002, HIST-003, CURR-003 | Compare historical execution JSON and screenshot with the two current screenshots; inspect current feature input and assertion. | PARTIALLY CONFIRMED | MEDIUM | STUDENT AGREES: the claim is only partially confirmed |
| AI-004 | SRCH-10 / FIL-15 | CURR-001, CURR-002, CURR-004 | Compare same-selection JUnit outcomes, inputs, and elapsed times across two runs. | INCONCLUSIVE | LOW | STUDENT AGREES: the claim remains inconclusive |

Interpret status narrowly to the stated evidence. A passing current test does not prove that the historical screenshot discrepancy was transient; timing difference alone does not establish flakiness.
