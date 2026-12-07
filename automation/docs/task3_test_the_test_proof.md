# ST421 Task 3 - Test-the-Test Proof

## Selected test

- Test ID: `tests/test_production_safety.py::test_navigation_safety`
- Scope: local deterministic unit test for URL classification.
- Why safe: It only calls `ProductionSafetyPolicy.is_blocked_navigation()` with URLs; it does not launch a browser or send HTTP requests to Rokomari.

## Mutation

Changed the public root URL parameter:

```text
Original: ("https://www.rokomari.com/", False)
Mutation: ("https://www.rokomari.com/", True)
```

The mutation incorrectly asserted that the public homepage is blocked. It is confined to the test oracle and is not AUT code or a live request.

## Proof table

| Stage | Source state | Expected observation | Actual observation | Evidence |
| --- | --- | --- | --- | --- |
| Baseline | Original parameter, unmodified | The navigation safety parameter test passes | `9 passed in 0.37s` | `evidence/task3/test_the_test/baseline.txt` |
| Mutation | Public root URL incorrectly expected blocked | The assertion detects the incorrect oracle and fails | `1 failed, 8 passed`; assertion reported `False is True` for the root URL | `evidence/task3/test_the_test/mutation.txt` |
| Restoration | Original `False` expected state restored | The test returns to baseline behavior | `9 passed in 0.17s` | `evidence/task3/test_the_test/restored.txt` |

## Detection

The assertion in `test_navigation_safety()` detected the mutation:

```python
assert policy.is_blocked_navigation(url) is blocked
```

The actual policy returned `False` for the public root while the mutated parameter requested `True`, so pytest failed the exact mutated parameter.

## Restoration and cleanup

- Restored line: `("https://www.rokomari.com/", False)`
- Verification: a case-insensitive exact search found no remaining `root URL + True` mutation.
- Final targeted test: `9 passed in 0.17s`.
- Known-good evidence: `evidence/task3/test_the_test/known_good.txt`.

No intentional mutation remains.
