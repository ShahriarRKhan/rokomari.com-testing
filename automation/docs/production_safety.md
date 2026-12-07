# Phase 2 — Production Safety

## Approved mode

The automation defaults to live Rokomari public, non-state-changing execution.

The default policy:

- Allows public GET/HEAD/OPTIONS requests.
- Blocks navigation to login, signup/register, checkout, payment, and cart routes.
- Blocks POST, PUT, PATCH, and DELETE browser requests.
- Blocks navigation outside the Rokomari host.
- Allows third-party resource requests such as images and scripts so public pages render.
- Rejects environment flags that enable authenticated, mutating, checkout, or payment behavior.

## Implementation

- `config/production_safety.py`: policy and URL classification.
- `tests/conftest.py`: browser-context route guard.
- `config/.env.example`: safe placeholder configuration.
- `tests/test_production_safety.py`: policy unit tests.
- `pytest.ini`: dedicated safety markers.

## Protected scenarios

The following source scenarios are `REQUIRES_AUTHORIZATION` and must not execute in the default live mode:

- REG-01 through REG-08
- LOG-01 through LOG-09

They may be automated only in an approved staging/test environment with explicitly authorized test accounts and cleanup.

## Explicit prohibitions

No implementation or fixture may:

- Create or modify accounts.
- Request or submit OTP.
- Guess passwords or brute-force credentials.
- Submit login forms.
- Access protected account areas.
- Logout an authorized account in an unintended scope.
- Add, modify, or delete cart or order state.
- Complete checkout or payment.
- Send mutating HTTP methods.
- Probe private APIs or authentication endpoints.
- Run high-volume or repetitive traffic.

## Fail-fast behavior

`ProductionSafetyPolicy.validate()` raises `RuntimeError` if an unsafe environment flag is enabled. Browser navigation also aborts blocked routes and mutating requests.

## Environment variables

Copy `config/.env.example` to `.env` only locally. Never commit credentials or real session data.

The default values keep authentication and all mutation disabled.
