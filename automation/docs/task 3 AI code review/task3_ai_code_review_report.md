# ST421 Task 3 - AI Code Review Report

## 1. Introduction

This report records the Task 3 AI code review of the existing Rokomari.com automation project. The review covered the Python/pytest/Playwright implementation, POM/BDD structure, safety controls, and existing evidence. Live account-changing actions were excluded.

## 2. Review methodology

- Independent role and project-specific prompt: `docs/task3_ai_review_prompt.md`.
- Inspection artifact: `docs/task3_repository_inspection.md`.
- Review comments: `docs/task3_ai_review_comments.md`.
- Severity: Critical, High, Medium, Low, Informational.
- Current verified environment: Windows 11, Python 3.14.8, pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1, Playwright 1.57.0.
- No Git repository was available.

## 3. AI review comments

Four comments were produced:

| ID         | Severity | Summary                                                            |
| ---------- | -------- | ------------------------------------------------------------------ |
| AI-REV-001 | High     | Protected navigation paths may not cover subpaths.                 |
| AI-REV-002 | High     | Public search assertions are too broad.                            |
| AI-REV-003 | Medium   | No-results assertion relies on body length and generic error text. |
| AI-REV-004 | Medium   | Author routes and IDs are hard-coded.                              |

Full details are in `docs/task3_ai_review_comments.md`.

## 4. Student evaluation

The student decisions are:

- AI-REV-001: Agree.
- AI-REV-002: Agree.
- AI-REV-003: Agree.
- AI-REV-004: Agree.

The AI-drafted reasons were approved and are retained in `docs/task3_agree_disagree_evaluation.md`. All decisions are evidence-based and no student decision is labeled as AI-created personal judgment.

## 5. Three implemented changes

### CHG-01

- Reference: AI-REV-001.
- Changed `ProductionSafetyPolicy.is_blocked_navigation()` to block exact protected paths and `/`-bounded subpaths.
- Retest: `python -m pytest tests/test_production_safety.py -q`
- Result: `10 passed`.
- Evidence: `docs/task3_before_after_evidence.md` and `evidence/task3/before_after/`.

### CHG-02

- Reference: AI-REV-002.
- Replaced broad search-page body/length fallback with URL, error, and result-card checks.
- Targeted retest: `python -m pytest tests/test_public_search.py -k "SRCH-10" -q`
- Result: failed honestly because Rokomari returned 49 cards rather than zero for the synthetic no-results query.
- Evidence: screenshot and execution metadata under `evidence/run_20261206T045228Z/`.

### CHG-03

- Reference: AI-REV-003.
- Replaced body-length no-results logic with a zero result-card requirement in the BDD step.
- Targeted retest: `python -m pytest tests/test_bdd_architecture.py -k "srch_10" -q`
- Result: failed because 49 cards were returned.
- Evidence: `docs/task3_before_after_evidence.md`.

## 6. Test-the-test experiment

The controlled mutation changed the public-root expected value from `False` to `True` in `test_navigation_safety`.

- Baseline: `9 passed`.
- Mutation: `1 failed, 8 passed`, with `False is True`.
- Restoration: `9 passed`.
- Mutation remains: none.

Full proof: `docs/task3_test_the_test_proof.md`.

## 7. Summary of outcomes

- AI review comments: 4.
- Agreed: 3.
- Disagreed: 0.
- Partially agreed: 1.
- Deferred: 0.
- Pending student review: 0.
- Changes implemented: 3.
- Test-the-test outcome: successful detection and restoration.

## 8. Limitations

- The synthetic no-results query did not produce a no-results page during the observed live run; it returned fallback catalog cards.
- Existing live behavior may change and is not a controlled test environment.
- CHG-02 and CHG-03 currently expose this mismatch as failing tests rather than falsely passing it.
- AI-REV-004 was not selected for implementation.
- Registration/login, checkout, and payment behavior were not executed.

## 9. Conclusion

The review produced traceable findings and three review-driven changes. The production-safety unit test suite passed after the subpath correction, and stronger search assertions revealed a real mismatch in live no-results behavior instead of accepting a broad page-length fallback. The mutation experiment demonstrated that the suite detects an incorrect test oracle and returns to green after restoration.
