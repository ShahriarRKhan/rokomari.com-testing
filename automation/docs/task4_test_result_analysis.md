# Task 4 — Test Result Analysis

## 5.1 | Raw results of 2 runs

Two automation runs used the same safe, public-only command:

```powershell
python -m pytest tests\test_public_search.py -q
```

| Run | Collected | Passed | Failed | Skipped | Errors | Duration |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `run_1001` | 6 | 5 | 1 | 0 | 0 | 138.201 s |
| `run_1002` | 6 | 5 | 1 | 0 | 0 | 146.229 s |

Both runs executed the homepage smoke test and five parameterized search cases. Both failed `SRCH-10`, which expected no products for `zzzz-no-such-rokomari-book-xyz-2026`. In both pytest outputs, the assertion counted 49 result-card elements instead of zero.

The named run folders include per-test logs, Playwright traces, screenshots, execution metadata, environment metadata, and machine-readable and human-readable summaries:

- [Run 1 — `run_1001`](../evidence/run_1001/)
- [Run 2 — `run_1002`](../evidence/run_1002/)
- [Raw results index](../evidence/task4/raw_results/README.md)

## 5.2 | AI analysis and my verification

No earlier Task 4 AI conversation or saved diagnosis was present. The root-cause statements are retrospective AI hypotheses, not quotations from a prior conversation.

| AI root-cause claim | My verification | Conclusion |
| --- | --- | --- |
| The no-results query led to a populated catalogue because the query was ignored or the page fell back to general products. | Both runs report 49 cards for the same query. Their screenshots show products while the query remains in the URL. | The symptom is confirmed; the exact application-side cause is not isolated. |
| A third-party survey-script HTTP 503 caused the failure. | Both logs record the 503, but both pytest outputs fail specifically at `result_card_count() == 0` with `49 != 0`. | Not supported as the direct cause; an indirect effect is not ruled out. |
| The first failure was a one-off timing/network flake. | An identical second run produced the same test and assertion failure. | Not supported by these runs. |

Detailed evidence and limits are in the claim table above and the [verification record](../evidence/task4/verification/verification_record.md).

## 5.3 | Test Summary Report

**Overall result: FAIL — repeatable no-results search discrepancy.** Both runs had five passing tests and one failing test. The repeatable failure and displayed products are confirmed, but the root cause is not yet isolated between application search behavior and the test locator.

This is not a full-suite result. Six tests were collected per run against a repository source scenario denominator of 46. Registration, login, filters, and other search scenarios were not covered.

The full summary is available in [`evidence/task4/test_summary_report.md`](../evidence/task4/test_summary_report.md).
