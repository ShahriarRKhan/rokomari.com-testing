# Phase 3 — BDD and POM Architecture

## Architecture

- Gherkin specifications: `features/`
- pytest-bdd step definitions: `step_definitions/`
- Browser Page Objects: `pages/`
- Browser fixtures and teardown: `tests/conftest.py`
- Test runners: `tests/test_bdd_architecture.py` and focused pytest modules
- Safety policy: `config/production_safety.py`
- Evidence: `evidence/`
- Reports: `reports/`

## Feature files

| Feature file | Scope |
| --- | --- |
| `features/search.feature` | Public search behavior |
| `features/author_publisher_filter.feature` | Observable public author/publisher controls |
| `features/registration_login.feature` | Explicitly blocked account scenarios |

## Page Objects

- `pages/base_page.py`: base URL and navigation
- `pages/home_page.py`: homepage and search input
- `pages/search_page.py`: public search navigation and result access
- `pages/filter_page.py`: public catalogue filter control discovery

No account Page Object contains account mutation or authentication actions.

## Fixtures

The browser fixture owns Chromium launch and teardown. The page fixture creates a fresh browser context per test and installs the production-safety route guard.

The evidence fixture creates run evidence directories.

## Scenario boundaries

- Search scenarios use public catalogue pages.
- Filter scenarios only observe controls and do not activate filters.
- Registration/login scenarios are tagged `@requires_authorization` and `@manual_only`.

## BDD conventions

- Scenario tags include source IDs such as `@SRCH-01`.
- Step definitions remain thin and delegate browser interaction to Page Objects.
- Assertions stay in step definitions or test-level validation.
- Independent browser contexts prevent shared session state.

## Current limitation

The feature files in this phase establish architecture and representative traces. They do not claim implementation of all 46 source scenarios. Full scenario implementation begins in Phase 4.

## Validation

Python compilation succeeded.

The representative pytest-bdd suite collected 5 scenarios and completed with 5 passes:

- 2 public search scenarios
- 1 public filter-control scenario
- 2 account-safety scenarios

The account scenarios are safety checks, not live account executions.
