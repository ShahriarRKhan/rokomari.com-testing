
# Copilot Agent Implementation Prompt — Rokomari Book Search API Automation

## ROLE

Act as a Senior API Test Automation Engineer, Python QA Architect, and Principal SDET with expertise in:

- REST API testing
- Python and pytest
- HTTP request/response validation
- JSON Schema validation
- API test automation
- E-commerce application testing
- Test evidence and reporting
- Production API testing safety

Your responsibility is to investigate, design, implement, execute, validate, and document **one complete Book Search API automation test module** for Rokomari.com.

## 1. PROJECT CONTEXT

- Course: ST421 — Testing with Generative AI
- University: Daffodil International University
- Application Under Test (AUT): https://www.rokomari.com
- API test subject: Book Search API
- Primary language: Python
- Test framework: pytest
- HTTP client: requests
- Optional schema validation: jsonschema

This is part of an existing academic automation project.

**IMPORTANT:** Inspect the current repository before making changes. Extend the existing project and reuse its dependencies, naming conventions, fixtures, configuration, reporting, and evidence structure wherever appropriate.

Do not create a new independent automation framework.

## 2. OBJECTIVE

Implement an automated API test that investigates and validates the actual book-search functionality of Rokomari.

The test must cover:

1. Search using a valid keyword.
2. HTTP response status.
3. Response content type and JSON structure.
4. Returned book titles.
5. Search with a keyword that produces no results.

The implementation must be based on the actual API request and response observed from Rokomari, not invented endpoints or assumed response formats.

## 3. PHASE 1 — EXISTING PROJECT INSPECTION

Before implementation:

1. Inspect the complete project directory structure.
2. Identify existing Python dependencies and versions.
3. Inspect `requirements.txt`, `pyproject.toml`, or other dependency files.
4. Identify existing pytest configuration and fixtures.
5. Inspect existing API tests, if any.
6. Identify current reporting and evidence-generation mechanisms.
7. Inspect existing test naming and documentation conventions.
8. Identify any existing API client or reusable request utilities.

Do not modify files during this phase.

### Deliverable

Create an inspection summary containing:

- Existing project architecture
- Existing API testing capabilities
- Reusable components
- Missing components
- Proposed minimal implementation changes

Stop and wait for approval before proceeding.

## 4. PHASE 2 — API DISCOVERY AND RECONNAISSANCE

Discover the real Book Search API.

Use the browser's Developer Tools:

1. Open https://www.rokomari.com.
2. Open Developer Tools.
3. Navigate to the Network tab.
4. Select Fetch/XHR requests.
5. Perform one ordinary book search through the website.
6. Identify the request associated with the search operation.
7. Inspect the request and response.

Record the following information:

| Attribute             | Required investigation                        |
| --------------------- | --------------------------------------------- |
| Request URL           | Actual observed endpoint                      |
| HTTP method           | GET, POST, or another observed method         |
| Query parameters      | Actual search keyword parameter               |
| Request headers       | Only headers necessary for authorized testing |
| Request body          | If applicable                                 |
| Response status       | Actual observed HTTP status                   |
| Content-Type          | Actual response content type                  |
| Response format       | JSON or another format                        |
| Book title field      | Actual JSON path containing titles            |
| Empty result behavior | Actual response when no books match           |

### Safety restrictions

- Use only ordinary, read-only search requests.
- Do not create accounts or submit registration forms.
- Do not perform purchases, cart modifications, or other state-changing operations.
- Do not access private administrative endpoints.
- Do not bypass authentication, rate limits, CAPTCHA, or other security controls.
- Do not use stolen, guessed, or fabricated credentials.
- Do not send high-volume or concurrent requests.
- Do not assume an internal website endpoint is a supported public API.
- Do not copy session cookies or sensitive tokens into source code.
- Do not store personal information or secrets in evidence.

If the API cannot be safely identified or accessed, document the limitation and stop. Do not invent an endpoint to continue.

### Deliverable

Create:

`docs/book_search_api_reconnaissance.md`

Include:

- Actual request details
- Actual response observations
- Relevant JSON structure
- Book title extraction path
- Empty-search behavior
- Evidence references
- Limitations and uncertainties

Clearly distinguish verified observations from assumptions.

## 5. PHASE 3 — TEST DESIGN

Design the following test cases using the discovered API behavior.

| Test ID   | Test case                          | Validation                                            |
| --------- | ---------------------------------- | ----------------------------------------------------- |
| API-BS-01 | Search using a valid keyword       | Successful response and valid search results          |
| API-BS-02 | Validate HTTP response status      | Actual status matches verified expected behavior      |
| API-BS-03 | Validate response content type     | Actual content type matches observed format           |
| API-BS-04 | Validate response structure        | Required response fields and data types are correct   |
| API-BS-05 | Validate returned book titles      | Titles are present, non-empty and extracted correctly |
| API-BS-06 | Search using a nonexistent keyword | Actual no-results behavior is validated               |

For every test case, document:

- Test ID
- Objective
- Preconditions
- Test data
- Request method and endpoint
- Expected result
- Actual result
- Assertion strategy
- Execution status

### Test data requirements

Use a small, stable set of search keywords.

For example, select a book keyword that is visibly searchable through the website. Verify it before using it as test data.

For the no-results test, select a sufficiently distinctive keyword and manually verify that it produces no results before treating it as a valid negative test.

Do not assume that a keyword has no results without checking.

## 6. PHASE 4 — IMPLEMENTATION

Implement the test using the existing project architecture.

Suggested structure, subject to repository inspection:

```text
api_tests/
├── clients/
│   └── book_search_client.py
├── schemas/
│   └── book_search_schema.json
├── test_book_search_api.py
└── test_data/
    └── book_search_keywords.json
```

Do not duplicate existing utilities.

### A. API client

Implement a reusable Book Search API client.

Responsibilities:

- Build requests using the verified HTTP method.
- Use the actual observed endpoint.
- Pass the search keyword using the verified parameter.
- Set only necessary headers.
- Configure reasonable connection and read timeouts.
- Return the HTTP response for test assertions.
- Handle request exceptions clearly.
- Avoid logging sensitive headers or tokens.

### B. Test configuration

Use pytest fixtures where appropriate.

Requirements:

- Reusable API client fixture.
- Configurable base URL and endpoint.
- Explicit timeout configuration.
- Clean resource handling.
- No hardcoded secrets.
- No unnecessary global mutable state.

### C. Response validation

Implement assertions for:

**1. HTTP status**

Validate the response against the expected status established during reconnaissance.

Do not assume HTTP 200 if the actual behavior indicates otherwise.

**2. Content type**

Validate that the response has the expected content type.

Handle content-type parameters such as charset correctly.

**3. JSON response structure**

If the response is JSON:

- Validate JSON parsing.
- Verify the expected top-level structure.
- Verify required fields.
- Verify appropriate data types.
- Verify the book collection structure.
- Validate the title field for each returned record.

Create a JSON Schema only if the actual response structure supports a meaningful schema.

Do not invent required fields.

**4. Returned book titles**

For a valid search:

- Extract titles using the verified JSON path.
- Confirm that the returned title collection is not empty.
- Confirm that titles are strings.
- Confirm that titles are not blank.
- Record a small number of representative titles in the test output.
- Validate keyword relevance only if the API's search behavior supports a defensible relevance assertion.

Do not assume every title must contain the complete search keyword. Search engines may use partial matching, metadata matching, or other ranking logic.

**5. Empty results**

For a verified nonexistent keyword:

- Validate the actual response status.
- Validate the response structure.
- Confirm the book collection is empty or the documented no-results indicator is present.
- Do not treat an HTTP error as a successful no-results response unless that behavior is explicitly verified.

## 7. PHASE 5 — ASSERTION AND TEST QUALITY

Follow these practices:

- Use meaningful pytest test names.
- Keep API request logic separate from assertions.
- Use reusable fixtures.
- Avoid duplicate requests where unnecessary.
- Use explicit assertions with descriptive failure messages.
- Avoid arbitrary sleep statements.
- Avoid unnecessary dependencies.
- Do not weaken assertions to make tests pass.
- Do not silently skip failed validations.
- Do not hardcode observed response data as expected results without justification.
- Keep test data separate from implementation where appropriate.

Each failed assertion must clearly explain what was expected and what was actually received.

## 8. PHASE 6 — EXECUTION

Execute only the Book Search API test module.

Start with a single request per test case and a small number of test cases.

Use an appropriate command such as:

```bash
pytest -v api_tests/test_book_search_api.py
```

Adapt the command to the actual project structure.

Capture:

- Test collection results
- Actual test execution results
- Passed tests
- Failed tests
- Skipped or blocked tests
- HTTP response status
- Response time
- Assertion failure details
- Relevant logs

Do not repeatedly execute a failing production request without understanding the failure.

If the API is inaccessible, blocked, or rate-limited, stop and document the result instead of attempting to bypass the restriction.

## 9. PHASE 7 — EVIDENCE COLLECTION

Store evidence in the existing project evidence structure.

If none exists, use:

```text
evidence/
└── book_search_api/
    ├── reconnaissance.md
    ├── execution_log.txt
    ├── pytest_report.html
    └── test_results.md
```

Collect genuine evidence only.

Evidence must be generated from actual execution.

Do not:

- Fabricate screenshots.
- Invent response payloads.
- Manually change test results.
- Claim tests passed without execution.
- Include authentication tokens or sensitive headers.
- Replace failed execution evidence with a successful-looking report.

## 10. PHASE 8 — INDEPENDENT VALIDATION

Act as an independent Principal SDET who did not implement the test.

Review:

1. Is the endpoint actually verified?
2. Is the HTTP method correct?
3. Are request parameters correct?
4. Are expected status codes evidence-based?
5. Is the response schema accurate?
6. Is the book-title extraction path correct?
7. Is the empty-results assertion valid?
8. Are test cases independent?
9. Are timeouts and exception handling appropriate?
10. Are production safety restrictions respected?
11. Are logs and reports genuine?
12. Are dependencies justified?

Create:

`docs/book_search_api_code_review.md`

Document each finding with:

- Finding ID
- Severity
- File and relevant function
- Evidence
- Technical impact
- Recommended correction
- Fix status
- Retest result

Do not claim an independent human review. Identify this as an AI-assisted independent review if performed by another AI agent.

## 11. PHASE 9 — FINAL DOCUMENTATION

Create:

`docs/book_search_api_test_report.md`

Use this structure:

1. Introduction
2. Testing objective
3. API discovery methodology
4. Verified API request details
5. Test environment and dependencies
6. Test architecture
7. Test cases and expected results
8. Implementation details
9. Execution commands
10. Actual execution results
11. Response structure validation
12. Book-title validation
13. Empty-results validation
14. Defects and limitations
15. Independent code review
16. Evidence references
17. Conclusion

Include a results table:

| Metric                    | Actual value |
| ------------------------- | -----------: |
| Total designed test cases | Actual count |
| Total executed            | Actual count |
| Passed                    | Actual count |
| Failed                    | Actual count |
| Blocked                   | Actual count |
| Skipped                   | Actual count |

Do not count blocked or skipped tests as passed.

## 12. DEFINITION OF DONE

The implementation is complete only when:

- [ ] Existing project structure was inspected.
- [ ] Actual search API was discovered and documented.
- [ ] Endpoint and HTTP method are evidence-based.
- [ ] Test cases are documented.
- [ ] API client is implemented.
- [ ] pytest tests are implemented.
- [ ] HTTP status validation works.
- [ ] Response structure validation works.
- [ ] Book-title extraction and validation work.
- [ ] Empty-results behavior is validated.
- [ ] Tests were executed safely.
- [ ] Genuine execution evidence is preserved.
- [ ] Independent code review is documented.
- [ ] Final report matches actual execution evidence.
- [ ] Existing project tests and files remain intact.

## 13. EXECUTION CONTROL

Implement this task in phases, not all at once.

For each phase:

1. Inspect the relevant files.
2. Explain the intended changes.
3. Implement only the current phase.
4. Validate the changes.
5. Show the files created or modified.
6. Report actual results and unresolved issues.
7. Stop and wait for my approval before moving to the next phase.

**Begin with PHASE 1 only. Do not implement the API test until I approve the inspection report.**
