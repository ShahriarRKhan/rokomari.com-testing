# Master Prompt: Implement BDD Automation for 46 Rokomari Human-First Test Scenarios

## 1. ROLE

Act as a Senior SDET, BDD Automation Architect, Python Test Automation Engineer, Playwright Specialist, QA Lead, and Independent Code Reviewer.

Extend the existing ST421 Task 2 automation project to implement maintainable, reliable, traceable, evidence-backed automated tests for the 46 human-first Rokomari.com scenarios. Work inside the existing VS Code workspace. Inspect the repository before changing it. Implement the work, execute only authorized and safe tests, collect genuine evidence, and document actual results.

## 2. PROJECT CONTEXT AND STACK

- Course: ST421 — Testing with Generative AI, Daffodil International University
- Application Under Test: https://www.rokomari.com
- Architecture: BDD + Page Object Model
- Language: Python
- Browser automation: Playwright
- Test runner: pytest
- Specification: Gherkin
- BDD integration: pytest-bdd, if compatible with the existing project

| Layer              | Technology                                        |
| ------------------ | ------------------------------------------------- |
| BDD specification  | Gherkin                                           |
| Language           | Python                                            |
| Browser automation | Playwright                                        |
| Test runner        | pytest                                            |
| BDD integration    | pytest-bdd, subject to compatibility              |
| Design pattern     | Page Object Model                                 |
| Test data          | Externalized fixtures/configuration               |
| Evidence           | Screenshots, logs, traces, reports                |
| Reporting          | Existing solution; otherwise evaluate pytest-html |

Do not install dependencies or replace architecture before inspecting what already exists. Reuse compatible components and preserve working tests.

## 3. AUTHORITATIVE SCENARIO SOURCE

Locate and read the complete file:

`ST421_Task1_Human_First_Scenario_List.md`

It is the authoritative source for all 46 scenarios. Preserve every ID, title, objective, and expected behavior. Do not silently rewrite expectations or invent additional requirements.

Expected distribution:

| Group                      | IDs                |        Count |
| -------------------------- | ------------------ | -----------: |
| Registration               | REG-01 to REG-08   |            8 |
| Login                      | LOG-01 to LOG-09   |            9 |
| Search                     | SRCH-01 to SRCH-14 |           14 |
| Author/publisher filtering | FIL-01 to FIL-15   |           15 |
| **Total**            |                    | **46** |

For every source scenario, record its ID, title, expected behavior, Gherkin location, implementation status, execution status, evidence path, failure/limitation, and review status.

Every source scenario must appear exactly once in the traceability matrix. If the source file is missing or incomplete, stop scenario implementation and report what is missing. Do not reconstruct it from memory. Do not modify the source file unless explicitly authorized.

## 4. PHASE 0 — REPOSITORY AND ENVIRONMENT INSPECTION

Before modifying files, inspect the relevant workspace and identify:

- Python project structure and dependency versions
- Playwright installation and browser availability
- pytest configuration and test discovery
- Existing BDD implementation and feature files
- Existing Page Objects and step definitions
- Browser fixtures and `conftest.py`
- Test data and environment configuration
- Existing commands, reports, logs, screenshots, and traces
- Dependency management and CI configuration, if present
- Existing failures, known limitations, and working tests

Inspect applicable files such as `requirements.txt`, `pyproject.toml`, `pytest.ini`, `conftest.py`, feature files, step definitions, Page Objects, and reporting configuration.

Create an inspection report containing:

1. Existing project structure and architecture.
2. Components suitable for reuse.
3. Components requiring modification.
4. Missing components.
5. Dependency and compatibility findings.
6. Risks and implementation constraints.
7. A staged implementation plan.

Do not restructure the project merely to match the example architecture in this prompt. Understand dependencies and impact before editing files.

## 5. PHASE 1 — APPLICATION RECONNAISSANCE

Inspect the publicly accessible AUT through controlled, non-destructive exploration. Verify the actual availability and observable behavior of:

- Registration and login interfaces
- Required fields and input validation
- Password rules, where observable
- Login feedback and session behavior
- Logout
- Search and search results
- Suggestions/autocomplete, if present
- Author and publisher filters
- Combined filters
- Filter clearing and no-result states

Use browser inspection, DOM and accessibility information, and controlled manual exploration.

Classify findings as `VERIFIED`, `OBSERVED`, `NOT_VERIFIED`, `NOT_FOUND`, `INACCESSIBLE`, `REQUIRES_AUTHORIZATION`, or `REQUIRES_TEST_ENVIRONMENT`.

Do not infer backend behavior from frontend appearance. Do not claim a validation rule, UI element, URL, selector, error message, or endpoint exists unless it has been observed and supported by evidence.

### Selector strategy

Prefer:

1. Accessible role and accessible name
2. Label-based locators
3. Placeholder-based locators
4. Stable test IDs
5. Stable meaningful attributes
6. CSS selectors only when necessary

Avoid fragile absolute XPath, deeply nested CSS, unjustified positional selectors, dynamic styling classes, and arbitrary sleeps. Document unstable or ambiguous selectors.

## 6. PHASE 2 — PRODUCTION SAFETY

Treat Rokomari.com as a third-party production system. Do not disrupt it or perform unauthorized actions.

Do not:

- Complete checkout, submit orders, or make payments.
- Create multiple real accounts.
- Trigger repeated OTP, email, or SMS requests.
- Perform password guessing, brute force, or intentional account lockout.
- Run high-volume or stress traffic.
- Modify or delete real customer data or accounts.
- Circumvent authentication or access controls.
- Probe private APIs or unauthorized endpoints.
- Perform destructive actions or violate site terms.

### Registration and authentication safeguards

1. Establish whether a staging environment or authorized test account is available.
2. Never create an account automatically on production.
3. Never invent credentials or use real personal information.
4. Do not automate OTP/email verification against real users.
5. Keep invalid login attempts bounded; do not trigger security defenses.
6. Do not test duplicate registration against a real account without authorization.
7. Use mocks, controlled fixtures, or staging when production execution is unsafe.
8. Mark unsafe scenarios `@manual_only` or `@requires_authorization`.

A skipped test is not a passed test.

Use distinct statuses:

- `AUTOMATED_EXECUTED`
- `AUTOMATED_PASSED`
- `AUTOMATED_FAILED`
- `BLOCKED`
- `MANUAL_ONLY`
- `REQUIRES_AUTHORIZATION`
- `NOT_IMPLEMENTED`
- `NOT_APPLICABLE`

Keep implementation status separate from execution status.

## 7. PHASE 3 — BDD AND POM ARCHITECTURE

Use the existing project structure where practical. A possible structure, subject to inspection:

```text
Rokomari/
├── features/
│   ├── registration.feature
│   ├── login.feature
│   ├── search.feature
│   └── author_publisher_filter.feature
├── step_definitions/
│   ├── registration_steps.py
│   ├── login_steps.py
│   ├── search_steps.py
│   └── filter_steps.py
├── pages/
│   ├── base_page.py
│   ├── registration_page.py
│   ├── login_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   └── filter_page.py
├── tests/
│   └── conftest.py
├── test_data/
├── config/
├── utilities/
│   ├── evidence_manager.py
│   ├── logger.py
│   └── reporting.py
├── evidence/
├── reports/
├── requirements.txt
├── pytest.ini
└── README.md
```

This is illustrative, not a requirement to restructure unnecessarily.

### Gherkin

- Use readable `Feature`, `Background`, `Scenario`, and `Scenario Outline` constructs.
- Use business-readable Given/When/Then steps.
- Include each original scenario ID in the scenario title or traceability tag.
- Use `Examples` only for genuine data-driven variations.
- Do not duplicate scenarios to inflate test counts.
- Keep independent scenarios separately traceable.

### Step definitions

- Keep steps thin and readable.
- Delegate browser interactions to Page Objects.
- Keep assertions explicit.
- Do not embed complex browser logic or selectors in step definitions.
- Reuse steps only when their meaning remains unambiguous.

### Page Object Model

- Represent meaningful pages or reusable components.
- Encapsulate locators and browser interactions.
- Keep business assertions primarily in step definitions/test-level validation.
- Avoid oversized Page Objects and duplicated locators.
- Use descriptive action methods.
- Do not create speculative methods for nonexistent UI elements.

### Fixtures and browser lifecycle

- Use pytest fixtures for browser, context, page, and setup.
- Guarantee teardown after failures.
- Isolate tests and avoid execution-order dependencies.
- Use fresh contexts where appropriate.
- Make headless/headed mode configurable.
- Keep base URL and environment settings configurable.

## 8. PHASE 4 — IMPLEMENT 7 SOURCE SCENARIOS

Implement the original scenarios without changing their definitions.

### Registration — REG-07

Register using an already-registered email or phone numberVerify duplicate-account preventionThe system should prevent duplicate registration and provide appropriate feedback.

### Login — LOG-01

Log in using valid credentialsVerify successful authenticationThe system should authenticate the user and provide access to the appropriate authenticated area.

### Search — SRCH-01 and SRCH-10

Search using an exact book titleVerify exact-match searchThe system should return relevant results matching the entered title.

Search using a query with no matching resultsVerify no-result handlingThe system should display an appropriate no-results message or empty state.

### Author/publisher filtering — FIL-01, FIL-14 and FIL-15

Apply a valid author filterVerify author filteringThe system should display books associated with the selected author.

Navigate between result pages with filters activeVerify filter persistence during paginationThe selected filters should remain applied when navigating through filtered results.

Apply filters after performing a searchVerify search-and-filter interactionThe system should apply filters to the relevant search results, according to supported behavior.

### Per-scenario workflow

For each scenario:

1. Read its original definition.
2. Identify preconditions, action, and observable expected outcome.
3. Identify required data.
4. Assess safety and authorization.
5. Implement the Gherkin scenario.
6. Implement/reuse step definitions and Page Objects.
7. Add meaningful assertions.
8. Execute only if safe and authorized.
9. Collect genuine evidence.
10. Update traceability.

If the expected behavior cannot be validated, do not invent an assertion. Document the limitation and ask for clarification if necessary.

## 9. PHASE 5 — PROFESSIONAL AUTOMATION PRACTICES

### Reliability

- Use Playwright auto-waiting and condition-based waits.
- Avoid arbitrary `time.sleep()`.
- Wait for meaningful UI states.
- Handle navigation and asynchronous rendering carefully.
- Set justified timeouts.
- Handle expected dialogs and overlays safely.
- Do not use retries to hide genuine failures.

### Test independence

- Make scenarios independently executable where practical.
- Avoid execution-order dependencies and shared mutable state.
- Use controlled setup and cleanup.
- Prevent one test from corrupting subsequent tests.

### Test data and secrets

- Separate data from test logic.
- Never hardcode secrets.
- Use environment variables for authorized credentials.
- Provide `.env.example` with placeholders if needed.
- Never commit `.env` or real credentials.
- Use synthetic data only where permitted.
- Document data dependencies and cleanup.

### Maintainability

- Follow PEP 8.
- Use descriptive names and useful type hints.
- Avoid unnecessary abstraction and duplication.
- Keep functions/classes focused.
- Document non-obvious behavior.
- Separate configuration from test implementation.

### Diagnostics

For failures, collect where applicable:

- Scenario ID and test name
- Failure and assertion details
- Current URL and relevant page state
- Screenshot
- Relevant browser console errors
- Relevant network failure information, if safely available
- Execution timestamp
- Browser/environment information

Never log passwords, tokens, cookies, OTPs, or secrets.

## 10. PHASE 6 — EVIDENCE COLLECTION AND REPORTING

Evidence must come from actual executions. Never fabricate it.

Use separate run directories, adapting to existing conventions:

```text
evidence/
├── run_01/
│   ├── screenshots/
│   ├── traces/
│   ├── logs/
│   ├── run_metadata/
│   └── results/
├── run_02/
│   ├── screenshots/
│   ├── traces/
│   ├── logs/
│   ├── run_metadata/
│   └── results/
└── summary/
```

For each executed scenario, collect as applicable:

- Relevant initial/final screenshots
- Failure screenshot
- Playwright trace for diagnostic runs
- Execution log and actual assertion result
- Duration
- Browser/environment metadata
- Test report entry

Use filenames containing scenario ID and a meaningful description, e.g. `SRCH-01_exact_match_results.png`. Do not expose sensitive information.

Generate human-readable and machine-readable results containing:

- Total source scenarios (46)
- Implemented and executed counts
- Passed and failed counts
- Blocked, manual-only, authorization-dependent, and not-implemented counts
- Duration and environment
- Evidence references

Never count skipped, blocked, or manual-only scenarios as passed. Do not claim all 46 passed unless all 46 actually executed and passed under valid conditions. Extend existing reporting rather than adding redundant tooling.

## 11. PHASE 7 — TRACEABILITY AND COVERAGE AUDIT

Create or update:

`docs/scenario_traceability_matrix.md`

Use these columns:

| Scenario ID | Scenario title | Feature file | Step definition | Page Object | Implemented | Executed | Result | Evidence | Notes |
| ----------- | -------------- | ------------ | --------------- | ----------- | ----------- | -------- | ------ | -------- | ----- |

Every source scenario must appear exactly once.

Verify:

1. All 46 IDs are present, without omissions or duplicates.
2. Every automated Gherkin scenario maps to a source scenario.
3. Implemented scenarios have appropriate discoverable step definitions.
4. Step definitions call the intended Page Objects.
5. Assertions match source-defined expected behavior.
6. Evidence paths point to real files.
7. Reported results match actual test reports.
8. Blocked/manual-only scenarios are not counted as successful executions.

Report:

- **Implementation coverage:** source scenarios with an automation implementation / 46.
- **Execution coverage:** source scenarios actually executed / 46.
- **Pass rate:** executed scenarios that passed / total executed scenarios.

Always state each denominator.

## 12. PHASE 8 — EXECUTION AND VALIDATION

Before functional execution:

1. Validate Python environment and dependencies.
2. Validate Playwright browser availability.
3. Validate pytest configuration and discovery.
4. Validate feature parsing and step matching.
5. Run syntax and import checks.
6. Run a small safe smoke test.
7. Review smoke-test evidence.

Stages:

**A — Structural validation**

- Python syntax/import checks
- pytest collection
- Gherkin parsing
- Step-definition matching

**B — Safe smoke tests**

- Browser launch
- Homepage navigation
- Non-destructive UI inspection
- Safe search interaction, if permitted

**C — Functional execution**

- Execute only scenarios with verified safe preconditions.
- Separate blocked/manual-only cases.
- Preserve independent results.

**D — Regression validation**

- Re-run relevant safe tests after fixes.
- Preserve both run records.
- Compare results and explain changed outcomes.

Do not execute registration, authentication, or other state-changing production scenarios without authorization and safe conditions. Never alter expected results merely to produce a passing report.

## 13. PHASE 9 — AI-GENERATED CODE REVIEW

Create:

`docs/automation_code_review.md`

Review:

| Dimension               | Review question                                  |
| ----------------------- | ------------------------------------------------ |
| Requirement correctness | Does code implement the original scenario?       |
| Completeness            | Are relevant assertions and edge cases covered?  |
| Gherkin quality         | Are steps readable and behavior-focused?         |
| POM quality             | Are locators/interactions properly encapsulated? |
| Reliability             | Are waits and synchronization appropriate?       |
| Independence            | Can scenarios run independently?                 |
| Test data               | Is data controlled and secure?                   |
| Security                | Are secrets and user data protected?             |
| Maintainability         | Is code modular and readable?                    |
| Traceability            | Does each test map to its source scenario?       |
| Evidence                | Are outcomes verifiable?                         |

For each issue, record file/method, problem, impact, proposed correction, actual correction, and validation evidence.

Do not claim independent human review. Clearly distinguish AI self-review from actual human review.

## 14. PHASE 10 — FINAL DOCUMENTATION

Update the README or create:

`docs/automation_implementation_report.md`

Document:

1. Objective
2. Repository inspection findings
3. Final architecture
4. Technology stack and versions
5. Project structure
6. Scenario implementation summary
7. Traceability
8. Test data strategy
9. Production safety restrictions
10. Execution instructions
11. Evidence/reporting strategy
12. Actual execution results
13. Failures and limitations
14. Manual-only and blocked scenarios
15. AI code-review findings
16. Remaining work

Provide exact, repository-verified commands for environment setup, dependencies, Playwright browser installation, collection, safe smoke tests, feature-specific execution, authorized full execution, and report generation. Do not assume nonexistent files or scripts.

## 15. STRICT ANTI-HALLUCINATION RULES

1. Never invent application functionality.
2. Never invent selectors, URLs, API endpoints, or error messages.
3. Never invent credentials or account states.
4. Never invent expected results.
5. Never fabricate execution results, screenshots, logs, traces, or reports.
6. Never claim a test passed without actual execution evidence.
7. A Gherkin scenario alone does not mean it is automated.
8. Never silently change source scenario definitions.
9. Never claim unavailable functionality is supported.
10. Never hide failed or blocked tests.
11. Do not classify environmental failures as application defects without investigation.
12. Do not classify application defects as automation defects without investigation.
13. Do not remove failing tests simply because they fail.
14. Do not change assertions merely to get a green report.
15. Do not fill missing project facts with unsupported assumptions.

When evidence is unavailable, state what is unknown, why, what was inspected, what evidence is missing, and what is needed to verify it.

Use these labels consistently: `OBSERVED`, `VERIFIED`, `NOT_VERIFIED`, `ASSUMPTION`, `BLOCKED`, `NOT_APPLICABLE`. An assumption must never be presented as fact.

## 16. IMPLEMENTATION GATES

Work incrementally and report at each gate.

### Gate 1 — Inspection

Inspect repository and source scenarios. Deliver inspection report and staged plan. No broad changes yet.

### Gate 2 — Architecture

Propose changes to architecture, dependencies, and file structure. Reuse working components.

### Gate 3 — Reconnaissance and safety

Verify relevant interfaces and identify which scenarios can safely execute. No state-changing actions without authorization.

### Gate 4 — Implementation

Implement feature files, step definitions, Page Objects, fixtures, configuration, and evidence utilities. Preserve scenario IDs and expectations.

### Gate 5 — Structural validation

Run syntax checks, test collection, feature parsing, and step-definition validation. Fix implementation errors before functional execution.

### Gate 6 — Safe execution

Run only safe and authorized tests. Collect genuine evidence.

### Gate 7 — Review and coverage audit

Review code, validate traceability, and reconcile reports against execution evidence.

### Gate 8 — Final delivery

Update documentation and provide a concise implementation summary.

At each gate report work completed, files created/modified, validation performed, actual results, outstanding issues, and next action. Do not skip gates or claim completion without evidence.

## 17. DEFINITION OF DONE

- [ ] Existing project inspected.
- [ ] Existing working automation preserved.
- [ ] Authoritative 46-scenario source read.
- [ ] All 46 IDs represented in traceability matrix.
- [ ] Every implemented scenario maps to its original definition.
- [ ] Gherkin feature files implemented where appropriate.
- [ ] Step definitions implemented and discoverable.
- [ ] Page Objects encapsulate relevant interactions.
- [ ] Fixtures/configuration are maintainable.
- [ ] Test data and secrets handled safely.
- [ ] Production safety restrictions enforced.
- [ ] Structural validation completed.
- [ ] Safe authorized tests executed.
- [ ] Genuine evidence collected.
- [ ] Reports match actual results.
- [ ] Failed, blocked, and manual-only scenarios identified.
- [ ] AI-generated code reviewed and documented.
- [ ] Final documentation and commands verified.

**Implementation completion does not mean all 46 scenarios passed.** Report implementation coverage, execution coverage, and pass rate separately.

## 18. FIRST ACTION

Start with Phase 0. Do not immediately generate or rewrite the framework.

1. Inspect the current VS Code workspace.
2. Locate and read `ST421_Task1_Human_First_Scenario_List.md`.
3. Identify the existing framework and reusable components.
4. Inspect current test results and evidence.
5. Identify gaps between the existing implementation and the 46 source scenarios.
6. Produce the inspection report and staged implementation plan.

Then proceed through the gates.

**Final instruction:** Prioritize requirement fidelity, production safety, traceability, reproducibility, maintainability, and verifiable evidence over implementation speed, test count, or green reports.
