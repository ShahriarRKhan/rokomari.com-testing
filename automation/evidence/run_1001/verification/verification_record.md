# Verification Record — Task 4

## Question

Does the `SRCH-10` no-results failure reproduce, and do the logs show that the survey-script HTTP 503 directly caused it?

## Procedure

Executed the same public-only test selection twice:

```powershell
python -m pytest tests\test_public_search.py -q
```

The test uses the query `zzzz-no-such-rokomari-book-xyz-2026`. The browser fixture permits only safe public navigation and GET/HEAD/OPTIONS requests.

## Results

| Run | Result | Failure detail |
| --- | --- | --- |
| `run_1001` | 5 passed, 1 failed | `SRCH-10`: expected 0 cards, counted 49 |
| `run_1002` | 5 passed, 1 failed | Same test and assertion; expected 0 cards, counted 49 |

The per-test logs in both runs record the same survey script HTTP 503. The terminal failure output in each run points to the result-card count assertion, and the final screenshots show products in the results area while the query remains in the URL.

## Conclusion and limits

The SRCH-10 failure and visible non-empty results reproduced in both runs. The 503 is not supported as the direct cause of the failed assertion. The underlying application or locator root cause is not isolated by these tests; further inspection of the search response and card locator is needed.

The six-test selection covers the homepage and five search cases only. It does not represent all 46 source scenarios and does not cover registration, login, or author/publisher filters.
