# ST421 Task 3 - Before / After Evidence

## CHG-01 - Protect blocked route subpaths

### Original code

See `evidence/task3/before_after/CHG-01_before.txt`.

The original implementation used exact path membership:

```python
return path in BLOCKED_PATHS
```

### Revised code

See `evidence/task3/before_after/CHG-01_after.txt`.

The implementation now matches exact protected paths and `/`-bounded subpaths:

```python
return any(
    path == blocked_path or path.startswith(f"{blocked_path}/")
    for blocked_path in BLOCKED_PATHS
)
```

### Targeted retest

Command:

```powershell
python -m pytest tests/test_production_safety.py -q
```

Actual result: `10 passed in 0.27s`.

### Evidence

- `evidence/task3/before_after/CHG-01_before.txt`
- `evidence/task3/before_after/CHG-01_after.txt`
- Terminal result observed during review.

## CHG-02 - Strengthen public search assertions

### Original code

See `evidence/task3/before_after/CHG-02_before.txt`.

The original assertion accepted broad body text or a body longer than 100 characters.

### Revised code

See `evidence/task3/before_after/CHG-02_after.txt`.

The revision rejects known application/server-error text, verifies `term=` in the URL, requires result cards for normal searches, and requires zero cards for SRCH-10.

### Targeted retest

Command:

```powershell
python -m pytest tests/test_public_search.py -k "SRCH-10" -q
```

Actual result: `FAILED`; `49` result cards were found when the assertion required `0`.

The actual page URL was `https://www.rokomari.com/search?term=zzzz-no-such-rokomari-book-xyz-2026`, with title `Search Page | Rokomari.com`.

### Evidence

- `evidence/task3/before_after/CHG-02_before.txt`
- `evidence/task3/before_after/CHG-02_after.txt`
- `evidence/run_20261206T045228Z/screenshots/SRCH-10_zzzz-no-such.png`
- `evidence/run_20261206T045228Z/run_metadata/tests_test_public_search_py__test_public_search_returns_or_handles_an_empty_state_SRCH-10-zzzz-no-such-rokomari-book-xyz-2026_execution.json`
- `evidence/run_20261206T045228Z/logs/tests_test_public_search_py__test_public_search_returns_or_handles_an_empty_state_SRCH-10-zzzz-no-such-rokomari-book-xyz-2026.log`

## CHG-03 - Strengthen BDD no-results assertion

### Original code

See `evidence/task3/before_after/CHG-03_before.txt`.

The original assertion used absence of two error strings and a body-length threshold.

### Revised code

See `evidence/task3/before_after/CHG-03_after.txt`.

The revision requires zero result cards in the no-results BDD step.

### Targeted retest

Command:

```powershell
python -m pytest tests/test_bdd_architecture.py -k "srch_10" -q
```

Actual result: `FAILED`; the live step found `49` result cards where it required `0`.

### Evidence

- `evidence/task3/before_after/CHG-03_before.txt`
- `evidence/task3/before_after/CHG-03_after.txt`
- `evidence/run_20261206T045228Z/screenshots/SRCH-10_zzzz-no-such.png`
- `evidence/run_20261206T045228Z/run_metadata/tests_test_public_search_py__test_public_search_returns_or_handles_an_empty_state_SRCH-10-zzzz-no-such-rokomari-book-xyz-2026_execution.json`

## Outcome

- CHG-01: pass.
- CHG-02: the corrected oracle detected an actual live-search mismatch; the test failed honestly.
- CHG-03: the corrected BDD oracle independently detected the same mismatch.
- No production data or account state was changed.
