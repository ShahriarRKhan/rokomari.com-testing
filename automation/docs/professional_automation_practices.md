# Phase 5 — Professional Automation Practices

## Reliability

- Playwright auto-waiting is used for meaningful page states.
- Page, context, and navigation default timeouts are explicit.
- Fixed test sleeps and `networkidle` waits were removed from the main suite.
- Page Objects use DOM-visible conditions rather than arbitrary delays.

## Test independence

- Each test receives a fresh browser context and page.
- Browser launch is shared for efficiency only.
- Evidence is isolated in a run-ID directory.
- Account-safety scenarios do not mutate account state.

## Test data

- Search case IDs and queries are externalized in `test_data/search_cases.json`.
- `ROKOMARI_BASE_URL` and `HEADLESS` are environment-configurable.
- No passwords, tokens, cookies, or personal credentials are committed.

## Diagnostics

For each test, the fixture captures:

- Final screenshot
- Playwright trace
- Current URL
- Page title
- Test outcome
- Console error messages
- Failed HTTP responses with status and URL
- Timestamp and platform metadata

Sensitive values are not logged.

## Reporting

- pytest HTML report: `reports/report.html`
- Run evidence: `evidence/<run-id>/`
- Metadata: `evidence/<run-id>/run_metadata/`
- Screenshots: `evidence/<run-id>/screenshots/`
- Traces: `evidence/<run-id>/traces/`
- Results: `evidence/<run-id>/results/`

## Remaining limitation

Third-party console or network noise may be visible on public pages. It is retained as diagnostic evidence and is not classified as an application defect without investigation.
