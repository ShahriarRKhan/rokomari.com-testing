# Two-run results comparison

**Run 1:** `run_20261209T122029Z_bdd_architecture`  
**Run 2:** `run_20261209T123324Z_bdd_architecture_repeat`  
**Historical reference:** `run_20261206T041216Z` (incomplete aggregate evidence)

## 5.1 Raw results

| Metric | Run 1 | Run 2 | Change |
|---|---|---|---|
| Collected | 7 | 7 | 0 |
| Passed | 7 | 7 | 0 |
| Failed | 0 | 0 | 0 |
| Skipped | 0 | 0 | 0 |
| Errors | 0 | 0 | 0 |
| Pass rate | 100% (7/7) | 100% (7/7) | 0 percentage points |
| Failure rate | 0% (0/7) | 0% (0/7) | 0 percentage points |
| Run-summary duration | 144.437s | 207.276s | +62.839s (+43.5%) |
| JUnit duration | 143.211s | 205.436s | +62.225s |
| Exit code | 0 | 0 | unchanged |

Rates use executed test cases as the denominator; skipped cases are excluded from passes and failures. Both current runs have zero skipped. Run summary timers and JUnit suite timers differ because their start/end boundaries differ.

## Historical comparison limitations

The archive preserves five passing per-test JSON outcomes, but no aggregate total, failed/skipped/error count, exit code, or duration. Thus the retained-record rate is 5/5 (100%) only for those five saved browser records; a historical full-run pass rate is **unknown**. It is not valid to call the historical run 5/5 tests collected.

| Test | Description | Historical | Run 1 | Run 2 | Historical → Run 2 |
|---|---|---|---|---|---|
| REG-07 | Duplicate registration blocked | UNKNOWN | PASS | PASS | UNKNOWN → PASS |
| LOG-01 | Login blocked without credentials | UNKNOWN | PASS | PASS | UNKNOWN → PASS |
| SRCH-01 | Exact-title search | PASSED | PASS | PASS | PASS → PASS |
| SRCH-10 | No-results search | PASSED | PASS | PASS | PASS → PASS |
| FIL-01 | Author filter | PASSED | PASS | PASS | PASS → PASS |
| FIL-14 | Search and filter | PASSED | PASS | PASS | PASS → PASS |
| FIL-15 | Filter pagination | PASSED | PASS | PASS | PASS → PASS |

The two `UNKNOWN → PASS` rows mean no historical record was preserved; they do not establish that the tests were absent from the historical execution.

## Findings

- Both fresh executions passed all seven tests with identical test selection and feature inputs.
- The 5/5 retained historical browser outcomes match Run 2 as PASS, but historical aggregate comparability is limited.
- Run 2 took 62.839 seconds longer (43.5%). FIL-15 increased from 74.232s to 111.731s, the largest per-test increase.
- The survey script returned HTTP 503 in 5/5 browser metadata records for Run 1 and 4/5 for Run 2. SRCH-10 passed in both; Run 2's SRCH-10 metadata did not record a 503.

## Evidence references

Raw JUnit, summaries, screenshots, traces, and logs remain in their original run folders. See `automation/evidence/task4/run_20261209T123324Z_bdd_architecture_repeat/metadata/evidence_manifest.json` for paths and hashes.
