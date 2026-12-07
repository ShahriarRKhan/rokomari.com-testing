# Rokomari Automation

This directory contains the Playwright/pytest automation project.

## Structure

```text
automation/
├── features/
├── step_definitions/
├── pages/
├── tests/
├── test_data/
├── config/
├── utilities/
├── evidence/
├── reports/
├── docs/
├── requirements.txt
└── pytest.ini
```

## Setup

```powershell
Set-Location "automation"
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Validation and safe execution

```powershell
python -m compileall -q pages tests
python -m pytest --collect-only -q
python -m pytest -m smoke -q
python -m pytest -m search -q
```

Only public, non-state-changing Rokomari.com checks are implemented. Registration and login are blocked until an approved staging environment and test account are available.

## Application reconnaissance

```powershell
python utilities/reconnaissance.py
```

This writes public-page DOM observations and screenshots under `evidence/run_01/`. It does not submit registration or login forms and does not activate filters.

## BDD and POM architecture

Gherkin specifications are in `features/`. Step definitions are in `step_definitions/`, and browser behavior is encapsulated in `pages/`.

Run the architecture scenarios:

```powershell
python -m pytest tests/test_bdd_architecture.py --collect-only -q
python -m pytest tests/test_bdd_architecture.py -q
```

## Evidence and reports

```powershell
python -m pytest tests/test_bdd_architecture.py -q
python -m pytest -m smoke -q
python -m pytest -m search -q
python -m pytest tests/test_production_safety.py -q
```

Each run generates:

- HTML report: `reports/report.html`
- JUnit XML: `reports/results.xml`
- Machine summary: `evidence/<run-id>/results/summary.json`
- Human summary: `evidence/<run-id>/run_summary.md`
- Screenshots: `evidence/<run-id>/screenshots/`
- Traces: `evidence/<run-id>/traces/`
- Logs: `evidence/<run-id>/logs/`
- Environment/result metadata: `evidence/<run-id>/run_metadata/`

## Production safety

The default safety mode permits only public HTTP navigation and blocks:

- Authentication and login routes
- Registration routes
- Checkout and payment routes
- POST, PUT, PATCH, and DELETE requests
- Non-Rokomari navigation
- Environment flags that enable mutating/authenticated behavior

Do not set `ALLOW_AUTHENTICATION=true`, `ALLOW_ACCOUNT_MUTATION=true`, `ALLOW_CHECKOUT=true`, `ALLOW_PAYMENT=true`, or `ALLOW_MUTATING_METHODS=true` unless operating in an explicitly approved staging environment.
