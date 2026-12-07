# Raw Results — Task 4

Two identical public, non-state-changing runs were executed with:

```powershell
python -m pytest tests\test_public_search.py -q
```

| Run | Collected | Passed | Failed | Duration |
| --- | ---: | ---: | ---: | ---: |
| [`run_1001`](../../run_1001/) | 6 | 5 | 1 | 138.201 s |
| [`run_1002`](../../run_1002/) | 6 | 5 | 1 | 146.229 s |

Each run folder contains `screenshots/`, `traces/`, `logs/`, `run_metadata/`, and `results/`, plus a `run_summary.md`. The `logs/pytest_terminal_output.txt` files preserve the failure excerpt from each execution. The machine summaries and test-level execution metadata are the canonical counts and outcome records.

Both runs exercised the same five parameterized search cases and homepage smoke test. The repeated failure was `SRCH-10`; other five tests passed in each run.
