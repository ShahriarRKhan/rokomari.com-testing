# Gate 2 — Architecture and Safety Plan

## Approved target

The approved target is live Rokomari.com for public, non-state-changing checks only.

## Architecture

- Python
- pytest
- pytest-bdd for specification support
- Playwright for Chromium browser automation
- pytest-html for machine-readable/self-contained reports
- Small Page Object classes around observable public pages
- Traceability matrix outside code for all 46 source scenarios

## Safety boundaries

- No registration submission
- No login or logout automation
- No OTP or password requests
- No account mutation
- No checkout or payment
- No repeated invalid authentication attempts
- Low-frequency, sequential public HTTP/browser checks

## Initial implementation

- `requirements.txt`
- `pytest.ini`
- `tests/conftest.py`
- `pages/base_page.py`
- `pages/search_page.py`
- `tests/test_public_search.py`
- Evidence and report directories

## Blocked implementation

All registration and login scenarios are `REQUIRES_AUTHORIZATION` or `MANUAL_ONLY` until an approved staging environment and test account are provided.
