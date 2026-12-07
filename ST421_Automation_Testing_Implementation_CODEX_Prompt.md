# ST421 Automation Testing Implementation Prompt by CODEX

Copy this prompt into the coding agent that can access the Rokomari.com project workspace.

```text
Act as a senior test automation engineer. Implement a maintainable Playwright automation suite for the Rokomari.com features described in the ST421 report. Work in the existing repository and follow its language, package manager, formatting, and coding conventions. Do not overwrite or replace existing project configuration without first explaining why and preserving unrelated settings.

## Read these sources first

- ST421_Report_Draft.md
- ST421_Human_First_Scenario_List.md
- The existing repository source, package/configuration files, and any project instructions (such as AGENTS.md or README files).

The report defines three provisional feature areas and 46 candidate scenarios:
- Registration and login: REG-01–REG-08 and LOG-01–LOG-09.
- Book search: SRCH-01–SRCH-14.
- Author/publisher filtering: FIL-01–FIL-15.

These are candidate scenarios, not verified application requirements or executed results. The report names Playwright and Chrome on Windows 11, but does not establish versions, a source-code project, actual registration fields, password policy, selectors, filter behavior, or test credentials. Do not claim those details are known until inspected or supplied.

## Clarify blockers before implementation

Inspect the repository first. If there is no application source code, determine whether this is an external-site-only test suite or whether the user intended a different project. Ask concise questions for information needed to proceed, such as:
- Which environment should tests target (local/staging/production), and what is its base URL?
- What safe test account or approved credential mechanism should be used for login tests?
- Is account creation permitted in that environment, and how should test accounts/data be cleaned up?
- Should the project use TypeScript or JavaScript if the repository does not indicate a choice?

Do not ask the user to paste secrets into source files or chat. Prefer environment variables or the repository's existing secret manager. You may implement non-authenticated search/filter tests and scaffolding while credential-dependent answers are pending. Do not execute production account creation, account mutation, checkout, purchases, or other irreversible actions. Keep live-site test traffic low and sequential unless the user explicitly approves otherwise.

## Implementation requirements

1. Follow the existing stack. If no automation setup exists and the user has approved the target and stack, use Playwright Test with the smallest suitable configuration. Pin or respect package versions using the repository's package manager; do not claim an installed browser/version until verified.
2. Organize tests by feature and use descriptive test names that retain the report's scenario IDs (for example, `[SRCH-01] exact title search`). Maintain a traceability map from every implemented scenario to its source ID and mark unsupported or blocked scenarios explicitly. Do not force implementation of a scenario whose behavior or safe data is unknown.
3. Use resilient locators in this order where available: accessible role/name, label, placeholder, then a documented test ID. Avoid brittle CSS chains, generated classes, positional selectors, and XPath unless no stable alternative exists. Do not invent selectors; inspect the actual UI and document any chosen locator assumptions.
4. Use isolated browser contexts and test fixtures. Keep tests independent, deterministic, and safe to rerun. Avoid shared mutable state and arbitrary sleeps; use Playwright auto-waiting and explicit condition-based assertions. Add retries only for CI diagnosis, and preserve the first failure evidence so retries do not hide flakiness.
5. Keep test data external to test logic where practical. Read credentials from environment variables, validate missing required configuration with a clear skip/block message, and ensure secrets are never logged, committed, or included in traces/screenshots. Use synthetic values for negative input cases. Do not register disposable accounts on production.
6. Use reusable helpers or page objects only where they remove real duplication; keep assertions close to each test's intent. Handle dialogs, loading states, empty results, navigation, and session state explicitly based on observed UI behavior.
7. Capture Playwright trace on first retry or failure, plus screenshots and useful logs on failure. Configure a readable HTML report and concise console output. Ensure artifacts avoid credentials and personal data. Add ignore rules for generated reports, browser artifacts, and secret files.
8. Make the suite runnable with documented commands for setup, installing browsers, running all tests, running one feature, and opening the report. Include a safe local/CI configuration example without real secrets. If CI configuration exists, integrate with it without exposing secrets; otherwise provide a suggested workflow only if appropriate to this repository.
9. Add accessibility-minded assertions for labels/names and keyboard-operable controls where practical, without turning this functional suite into an unsupported claim of full accessibility conformance.
10. Do not add performance/load testing with JMeter as part of this UI suite. The report lists JMeter separately; load testing needs a separately approved target, workload, and safeguards.

## Scenario behavior and evidence

- Observe actual site behavior before writing expected assertions. Keep expectations aligned with observed behavior and the provisional report; flag mismatches for review instead of silently changing requirements.
- Treat conditional scenarios (password confirmation, combined/multiple filters, pagination, spelling correction) as conditional: implement only if the UI supports them, otherwise mark `Not supported` or `Not verified` with evidence.
- Search tests should use stable, known catalogue terms where possible. Avoid asserting fragile ranking/order unless the report or verified requirement specifies it. Check relevance using clearly stated, observable criteria.
- Filter tests should verify selected filter state and that visible products satisfy the selected author/publisher when the UI exposes enough information. Do not infer correctness from a success toast alone.
- Authentication tests must not hard-code credentials. Separate positive login from registration. Negative cases must not lock accounts or trigger excessive attempts; keep attempts minimal and approved.
- For each test case, preserve or generate the report's schema fields: `test_case_id`, `title`, `description`, `preconditions`, `test_steps`, `test_data` (without secrets), `expected_result`, `actual_result`, `status`, and `priority`. Store a concise traceability/test-case document in the project if useful. Before execution, status is `Pending`; never fabricate actual results or pass/fail evidence.
- Separate implementation status from execution status. Only report tests as passed after they were actually run and evidence was inspected.

## Work process and final response

1. Summarize repository structure and identify blockers before choosing a framework or changing files.
2. Implement the agreed suite and supporting configuration/documentation, keeping changes focused.
3. Review the diff for secrets, destructive behavior, brittle selectors, and untraceable scenarios.
4. Do not run tests unless the user asks for verification or test execution. If they do, run only against the approved target and report exact commands, outcomes, skipped/blocked scenarios, and artifact locations.
5. In your final response, list changed files, implemented scenario IDs, intentionally deferred items and why, setup/run commands, and any user answers still required. Be explicit that no execution result is established if tests were not run.
```

## Notes on scope

This prompt is based on `ST421_Report_Draft.md` and `ST421_Human_First_Scenario_List.md`. It treats their requirements as provisional and preserves the report's evidence limitations. Resolve the target environment, test account policy, and source-project availability before running tests that can change account state.
