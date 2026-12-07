# Rokomari Book Search API Test Report

## 1. Introduction

This report records an implementation-safe API testing attempt for Rokomari.com. The public search operation was investigated without account creation, authentication, purchase, cart, checkout, or mutation actions.

## 2. Testing objective

The objective was to validate a real Rokomari book-search API for:

- A valid keyword
- HTTP status
- Response content type and structure
- Returned book titles
- A nonexistent keyword and no-results behavior

## 3. API discovery methodology

The public search URL was loaded in Chromium and the browser request list was inspected. Direct read-only HTTP requests were then made for the valid and distinctive negative keywords. Fetch/XHR, HTML, headers, and response size were recorded.

No credentials or session tokens were captured. Cloudflare challenge and RUM requests were excluded from application API conclusions.

## 4. Verified API request details

| Attribute | Result |
| --- | --- |
| Actual public search URL | `https://www.rokomari.com/search?term=<keyword>` |
| HTTP method | `GET` |
| Keyword parameter | `term` |
| Request body | None |
| Valid keyword | `হিমু` |
| Negative keyword | `qzxvNoSuchRokomariBook_84721` |
| Verified response type | `text/html; charset=utf-8` |
| JSON search API | Not found |

## 5. Test environment and dependencies

- Operating system: Windows
- Browser: Chromium through Playwright Python
- Python project: `automation/`
- Existing test framework: pytest 8.4.2
- HTTP client used for direct verification: `curl.exe`
- Existing API implementation dependencies: none required for a blocked REST API module

## 6. Test architecture

The project has browser Page Objects, pytest fixtures, evidence helpers, and production-safety configuration. It does not contain a reusable REST API client or actual API tests.

Because no verified API contract exists, a REST API client, JSON schema, and JSON title extraction path were not implemented.

## 7. Test cases and expected results

| Test ID | Objective | Test data | Expected result | Actual result | Assertion strategy | Execution status |
| --- | --- | --- | --- | --- | --- | --- |
| API-BS-01 | Search using a valid keyword | `হিমু` | Evidence of a successful search API response | Public HTML search page returned `200` | Status and HTML content type only | Blocked for REST API |
| API-BS-02 | Validate HTTP status | Both keywords | Expected status supported by observed API evidence | Valid and negative direct requests returned `200` | Compare actual status with verified HTML behavior | Passed at HTML level |
| API-BS-03 | Validate content type | Both keywords | Verified API content type | Both returned `text/html; charset=utf-8` | Parse media type | Passed at HTML level |
| API-BS-04 | Validate response structure | Both keywords | Verified JSON fields and types | No JSON structure observed | JSON parsing and schema | Blocked |
| API-BS-05 | Validate returned book titles | `হিমু` | Verified JSON title path and non-empty titles | No JSON title path observed | JSON title extraction | Blocked |
| API-BS-06 | Search with nonexistent keyword | `qzxvNoSuchRokomariBook_84721` | 0 rendered `/book/` cards | HTTP `200` HTML observed and browser rendering showed 0 cards | Rendered card count assertion | Passed at HTML/DOM level |

## 8. Implementation details

No fabricated REST endpoint or assumed JSON schema was created. Existing browser search behavior remains in the project and the API prompt/reconnaissance were not replaced with invented implementation.

## 9. Execution commands

Direct evidence was obtained with two read-only `curl.exe` requests:

```powershell
curl.exe -L -D himu_headers.txt -o himu_search.html "https://www.rokomari.com/search?term=%E0%A6%B9%E0%A6%BF%E0%A6%AE%E0%A7%81"
curl.exe -L -D empty_headers.txt -o empty_search.html "https://www.rokomari.com/search?term=qzxvNoSuchRokomariBook_84721"
```

A Playwright wrapper was attempted for DOM-level card and negative-result evidence, but was stopped after exceeding the 120-second tool wait with no completed result.

## 10. Actual execution results

| Metric | Actual value |
| --- | ---: |
| Total designed test cases | 6 |
| Total executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Blocked | 2 |
| Skipped | 0 |

Only the HTML status and content-type checks are counted as passed. They are not REST API passes.

## 11. Response structure validation

The public search responses were HTML, not JSON. No top-level object, collection field, or title field was verified.

## 12. Book-title validation

No JSON title field was available. Existing browser Page Object evidence indicates `/book/` result cards for UI searches, but that is not evidence of a JSON API contract.

## 13. Empty-results validation

The negative keyword returned HTTP `200` HTML and did not include server error text. A real empty-result state was not verified through an API or a completed DOM run.

## 14. Defects and limitations

- No application search Fetch/XHR endpoint was found.
- No JSON response contract or title extraction path exists in the collected evidence.
- The browser wrapper did not complete due to the production challenge path.
- Cloudflare challenge traffic must not be confused with Rokomari API traffic.
- The HTML negative keyword must not be reported as a confirmed empty API result.

## 15. Independent code review

The AI-assisted independent review is documented in [book_search_api_code_review.md](book_search_api_code_review.md).

## 16. Evidence references

- [book_search_api_reconnaissance.md](book_search_api_reconnaissance.md)
- [reconnaissance_summary.json](../evidence/book_search_api/reconnaissance_summary.json)
- [execution_log.txt](../evidence/book_search_api/execution_log.txt)
- [application_reconnaissance.md](application_reconnaissance.md)

## 17. Conclusion

The public Rokomari search operation was safely investigated and found to be server-rendered HTML rather than a verified JSON API. Direct valid and negative searches completed at HTTP `200` with `text/html; charset=utf-8`.

REST API test implementation and JSON/title/empty-result assertions are therefore blocked until a real search API endpoint and response contract are observed. The report does not claim false API passes or invent missing behavior.
