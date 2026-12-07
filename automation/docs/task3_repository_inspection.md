# ST421 Task 3 - Repository Inspection

## 1. Repository structure observed

The reviewed project is under `automation/` and contains:

- `features/` - pytest-bdd Gherkin feature specifications.
- `step_definitions/` - scenario step implementations.
- `pages/` - Playwright Page Object classes.
- `tests/` - pytest modules and shared fixtures.
- `test_data/` - JSON search data.
- `config/` - production-safety policy.
- `utilities/` - evidence, reconnaissance, and reporting helpers.
- `docs/` - architecture and project reports.
- `evidence/` - prior execution metadata, screenshots, traces, and logs.
- `reports/` - generated HTML and XML reports.
- `requirements.txt` and `pytest.ini` - dependency and pytest configuration.

The workspace root also contains the human scenario list, implementation prompts, report drafts, and `4 codde review prompt.md`.

## 2. Technologies and versions verified

Verified in the current environment:

- Operating system: Windows 11.
- Python: 3.14.8.
- pytest: 8.4.2.
- pytest-bdd: 8.1.0.
- pytest-html: 4.1.1.
- Playwright Python package: 1.57.0.

The dependency manifest requests:

- `pytest==8.4.2`
- `pytest-bdd==8.1.0`
- `pytest-html==4.1.1`
- `playwright==1.57.0`

An existing `evidence/run_01/run_metadata/run_summary.md` states pytest 9.2.0, but current package inspection verifies 8.4.2. The historical summary is therefore inconsistent and is marked NOT VERIFIED as a present-environment statement.

## 3. Test architecture found

The project uses pytest, pytest-bdd, Playwright's Python synchronous API, Page Objects, a shared pytest fixture in `tests/conftest.py`, and a production-safety policy.

Browser lifecycle:

- A session-scoped Chromium browser fixture is created.
- A function-scoped page fixture creates a context, captures console errors and failed responses, starts tracing, takes a screenshot, writes metadata/logs, stops tracing, and closes the context.
- Context routing aborts mutating HTTP methods and blocked navigation.

Page Object responsibilities are split across `BasePage`, `SearchPage`, `FilterPage`, and `HomePage`. Step definitions implement Gherkin behavior. Test evidence is created per run.

## 4. Existing test and scenario inventory

### pytest test functions

- `tests/test_public_search.py`
  - `test_homepage_opens`
  - `test_public_search_returns_or_handles_an_empty_state`, parametrized with 5 search cases.
- `tests/test_bdd_architecture.py`
  - 7 pytest-bdd scenario entry points:
    - Duplicate registration blocked.
    - Valid login blocked.
    - Exact-title search.
    - No-results search.
    - Valid author filter.
    - Search plus author filter.
    - Filter pagination.
- `tests/test_production_safety.py`
  - `test_default_safety_policy_blocks_mutating_modes`
  - `test_navigation_safety`, parametrized with 8 URLs.

The current source also contains 5 Gherkin scenarios that are not state-changing: 2 search scenarios and 3 filter scenarios. The registration/login feature contains 2 blocked/manual-only scenarios.

The workspace's scenario traceability matrix identifies 46 source scenarios. The implemented/executed public subset is narrower than the 46-scenario candidate inventory.

## 5. Existing evidence and reports

Verified evidence includes:

- `evidence/run_01/` with reconnaissance metadata and screenshots.
- `evidence/run_20261206T041216Z/` with environment metadata, execution metadata, screenshots, and Playwright traces for 5 BDD execution files.
- `evidence/run_20261206T043256Z/run_metadata/environment.json`.
- `reports/report.html`.
- `docs/scenario_traceability_matrix.md`.

The HTML report and machine/human summaries should be treated as existing evidence to inspect during Phase 2, not as proof that all source scenarios passed.

## 6. Known failures or limitations supported by evidence

- Registration and login scenarios are blocked rather than executed.
- Checkout, payment, account mutation, and mutating HTTP methods are disabled.
- The traceability matrix labels many source scenarios as not implemented or not verified.
- Search tests use broad body-content or length assertions and do not establish every scenario-specific relevance oracle.
- The no-results assertion checks for absent server/application-error text and a nontrivial body; it does not prove the exact Rokomari empty-state behavior.
- An existing summary discrepancy exists for pytest 9.2.0 versus the current verified pytest 8.4.2.
- No Git repository was found, so Git diff/status evidence is unavailable for Task 3. Before/after evidence will require named copies or patches if changes are approved.
- Browser result freshness depends on the live public Rokomari site and network behavior.

## 7. Files selected for review and why

Proposed primary review files:

- `tests/conftest.py` - browser, routing, evidence, and teardown lifecycle.
- `tests/test_public_search.py` - assertions and test parametrization.
- `tests/test_production_safety.py` - safety invariant tests.
- `tests/test_bdd_architecture.py` - scenario collection and BDD wrappers.
- `pages/search_page.py` - URL encoding and search locators.
- `pages/filter_page.py` - route construction and filter state.
- `pages/base_page.py` - navigation and timeout behavior.
- `step_definitions/search_steps.py` - search assertions.
- `step_definitions/filter_steps.py` - filter actions and assertions.
- `config/production_safety.py` - production safety enforcement.
- `pytest.ini` - markers and report configuration.
- `requirements.txt` - dependency versions.
- `docs/scenario_traceability_matrix.md` - coverage and evidence claims.
- Existing execution metadata and reports - to compare claims with observed evidence.

## 8. Files that could not be inspected

- The local Git repository could not be inspected because no `.git` directory/repository is available.
- Raw browser report contents and all evidence files may require further bounded reads during review.
- Live Rokomari behavior is not being probed in this read-only phase.
- No source project code for Rokomari itself is present; this is an external automation project.

## 9. Proposed review scope

Review the Python/pytest/Playwright implementation, POM/BDD structure, test oracles, safety controls, isolation, evidence generation, reporting accuracy, and traceability claims. Registration/login and live account state should remain out of scope for execution.

## 10. Risks and safety constraints

- Do not submit registration or login forms.
- Do not checkout, pay, mutate account state, or change cart or account data.
- Do not enable mutating/authenticated environment flags.
- Keep browser routes limited to public GET/HEAD/OPTIONS navigation.
- Do not rely on live dynamic content as stable test data without controlled observations.
- Do not alter existing evidence during repository inspection.
- Do not fabricate or overwrite test output.
- A later test-the-test mutation must use a disposable local fixture or a reversible edit to a controlled test, with immediate restoration.

## Phase 1 disposition

Phase 1 repository inspection is complete. No project files were modified. Phase 2 may begin only after approval, as required by the master prompt.
