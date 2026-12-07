# Test Summary Report — Task 4

## Execution summary

| Run | Date/time UTC | Target | Collected | Passed | Failed | Skipped | Errors | Duration |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `run_1001` | 2026-12-06 05:19:20 | `https://www.rokomari.com` | 6 | 5 | 1 | 0 | 0 | 138.201 s |
| `run_1002` | 2026-12-06 05:22:06 | `https://www.rokomari.com` | 6 | 5 | 1 | 0 | 0 | 146.229 s |

- Environment: Windows 11, Python 3.14.8, headless browser.
- Target mode: live public, non-state-changing.
- Overall: **Fail — the same no-results search case failed in both runs.**

## Findings

`SRCH-10` searched for `zzzz-no-such-rokomari-book-xyz-2026` and expected zero product cards. Both runs counted 49 cards. The URL retained the query, and screenshots show a populated catalogue. The other five tests (homepage and four other search cases) passed in each run.

Both logs also recorded a third-party survey-script HTTP 503. The pytest failure points to the product-card count assertion, so the 503 is not established as the direct cause. The observed result is repeatable; whether the underlying issue is search response behavior or the test's result-card locator remains undetermined.

## Scope limitation

The automation repository lists 46 source scenarios, but these runs collected six automated tests only. Do not report this as a full-suite result. Registration, login, filters, and other search cases remain outside this report.

See the [raw run evidence index](raw_results/README.md), [AI claim assessment in the full report](../../docs/task4_test_result_analysis.md), and [verification record](verification/verification_record.md).
