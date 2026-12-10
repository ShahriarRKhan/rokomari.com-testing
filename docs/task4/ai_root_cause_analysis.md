# AI root-cause analysis

## Historical AI analysis

**Historical AI root-cause analysis: NOT AVAILABLE** in `run_20261206T041216Z`. Existing project Task 4 claims referring to `run_1001` and `run_1002` are not attributed to the specified archive. They are not represented here as historical AI responses.

## New AI-assisted analysis

The following claims were generated for this investigation from the available run evidence. They are not historical AI claims and do not imply that either fresh run failed.

| Claim | Test | New AI-assisted claim | Evidence | Confidence |
|---|---|---|---|---|
| AI-001 | SRCH-10 | A third-party survey-script HTTP 503 caused the no-results check to fail. | CURR-003, CURR-004, HIST-002 | MEDIUM |
| AI-002 | FIL-15 | Filter pagination is the largest contributor to the slower second run. | CURR-001, CURR-002, CURR-004 | HIGH |
| AI-003 | SRCH-10 | The historical no-results query was ignored and the page fell back to a catalogue. | HIST-002, HIST-003, CURR-003 | MEDIUM |
| AI-004 | SRCH-10 / FIL-15 | Runtime variation demonstrates a one-off timing/network flake. | CURR-001, CURR-002, CURR-004 | LOW |

Claim AI-002 is an observed timing contribution, not a proven application or network root cause. AI-003 describes a historical visual symptom whose cause is unresolved.
