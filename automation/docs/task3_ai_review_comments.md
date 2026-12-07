# ST421 Task 3 - AI Review Comments

| Comment ID | AI-REV-001 |
| --- | --- |
| Severity | High |
| Category | Security and data handling / production safety |
| File and location | `config/production_safety.py`, `ProductionSafetyPolicy.is_blocked_navigation()` |
| Observed code or behavior | `BLOCKED_PATHS` is a tuple of exact paths. `is_blocked_navigation()` compares `path` with tuple membership only. |
| Issue | Navigation to subpaths or trailing forms under protected areas may not match the exact blocked path. For example, exact `/checkout` is blocked, but a path such as `/checkout/confirm` is not covered by the tuple comparison. |
| Evidence | `config/production_safety.py` defines exact blocked paths and uses `return path in BLOCKED_PATHS`. `tests/test_production_safety.py::test_navigation_safety` tests exact URLs only and would not detect subpath bypasses. |
| Impact | The browser route guard may allow a protected or state-changing route that the policy intends to block. This weakens the production-safety defense. |
| Recommendation | Normalize and classify blocked path prefixes or explicit route segments, and add tests for subpaths such as `/login/help`, `/signup/confirm`, `/checkout/address`, `/payment/verify`, and `/cart/update`. |
| Confidence | High |
| Status | Not verified |

| Comment ID | AI-REV-002 |
| --- | --- |
| Severity | High |
| Category | Requirement fidelity / test design |
| File and location | `tests/test_public_search.py`, `test_public_search_returns_or_handles_an_empty_state()` |
| Observed code or behavior | The parametrized search test accepts the page if body text contains `Search`, contains `Showing`, or has more than 100 characters. |
| Issue | The assertion is not tied to the search scenario or URL. It can pass for an error page, redirect, unrelated landing page, or a page that happened to contain enough text. |
| Evidence | `tests/test_public_search.py` line 44 contains `assert "Search" in content or "Showing" in content or len(content) > 100`. There is no assertion on the requested term, search URL, result cards, or absence of application/server errors. |
| Impact | A broken search could be reported as passed, especially for dynamic or failing live responses. |
| Recommendation | Add scenario-aware assertions: verify the search response/URL contains the encoded term, verify result cards or an identified no-result state, and explicitly reject known error states. |
| Confidence | High |
| Status | Not verified |

| Comment ID | AI-REV-003 |
| --- | --- |
| Severity | Medium |
| Category | Test design / requirement fidelity |
| File and location | `step_definitions/search_steps.py`, `no_results_state()` |
| Observed code or behavior | The no-results step rejects two error strings and requires body text longer than 100 characters. |
| Issue | This defines “no results” through the absence of two generic error titles plus a length threshold rather than a Rokomari-specific empty-state marker or absence of result cards. |
| Evidence | `step_definitions/search_steps.py` contains the checks `Internal Server Error`, `Application Error`, and `len(body) > 100`. It does not inspect an empty-state locator or count result cards. |
| Impact | A normal catalog page or unrelated redirect could satisfy the scenario, making the no-results result ambiguous. |
| Recommendation | Establish and assert a verified Rokomari no-result UI marker or an observed combination of zero result cards and search-summary text. Keep known-error rejection separate. |
| Confidence | High |
| Status | Not verified |

| Comment ID | AI-REV-004 |
| --- | --- |
| Severity | Medium |
| Category | Reliability / maintainability |
| File and location | `pages/filter_page.py`, `FilterPage.apply_author()` |
| Observed code or behavior | Author IDs and names are stored as two hard-coded route mappings in `apply_author()`; the function raises if an author name is not in that mapping. |
| Issue | The code depends on live Rokomari author IDs and route names. The test suite has no local source for verifying or updating these values, and only two authors are supported. |
| Evidence | `pages/filter_page.py::apply_author()` maps “আগাথা ক্রিস্টি” to `/book/author/14131/agatha-christie` and “হুমায়ূন আহমেদ” to `/book/author/1/humayun-ahmed`. |
| Impact | Live catalog changes can make FIL-01/FIL-14 fail or prevent adding valid author scenarios. Failures may reflect stale test data rather than application behavior. |
| Recommendation | Externalize author test data and verify/capture the observed author route before execution. Prefer UI-discovered filter routes or clearly documented data-maintenance evidence. |
| Confidence | Medium |
| Status | Not verified |
