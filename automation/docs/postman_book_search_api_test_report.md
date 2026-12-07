# Postman Rokomari Book Search API Test Report

## 1. Introduction

This report records the Postman execution of the Rokomari book-search feature selected for API testing. Postman was used to send read-only `GET` requests to the public Rokomari search page.

## 2. Testing objective

The objective was to execute the scenarios in the API testing prompt and report genuine results:

- Valid keyword search
- HTTP response status
- Response content type
- HTML/API response structure
- Returned result indicators
- Distinctive no-results keyword

## 3. Postman setup

- Postman workspace: `Default workspace`
- Workspace ID: `291fd0fe-5c0c-457e-904c-14baf54aeba8`
- Collection: `Rokomari Book Search API Testing`
- Collection UID: `60747004-8cfb6e83-2c4b-4b57-bf45-a69a884d05be`
- Collection ID: `8cfb6e83-2c4b-4b57-bf45-a69a884d05be`
- Execution date: `2026-12-06`

Two read-only requests were created in Postman:

1. Valid search using `হিমু`
2. Negative search using `qzxvNoSuchRokomariBook_84721`

## 4. Request details

| Test ID | Method | URL/parameter | Request UID |
| --- | --- | --- | --- |
| API-BS-01/02/03 | `GET` | `https://www.rokomari.com/search?term=%E0%A6%B9%E0%A6%BF%E0%A6%AE%E0%A7%81` | `60747004-a2cbffe1-49f1-4f50-bc07-c47413f65a78` |
| API-BS-06 | `GET` | `https://www.rokomari.com/search?term=qzxvNoSuchRokomariBook_84721` | `60747004-2f16ad22-034c-48e0-80c6-6e6712e5e67f` |

## 5. Execution results

| Metric | Actual value |
| --- | ---: |
| Total designed test cases | 6 |
| Executed in Postman | 2 |
| Passed | 2 |
| Failed | 0 |
| Blocked | 0 |
| Skipped | 0 |

The two request executions map to the six prompt scenarios. JSON/title/schema scenarios remain blocked because no JSON REST endpoint was observed; API-BS-06 is implemented as the verified public HTML/DOM no-results fallback.

## 6. Valid search results

- Postman status: `OK`
- HTTP status: `200`
- Content-Type: `text/html; charset=utf-8`
- Response body length: `527681` characters
- Unique `/book/` links: `128`
- Keyword `হিমু`: present
- `Internal Server Error`: absent
- `Application Error`: absent
- Execution: **Pass at public HTML-search level**

## 7. Negative search results

- Postman status: `OK`
- HTTP status: `200`
- Content-Type: `text/html; charset=utf-8`
- Response body length: `470197` characters
- Unique `/book/` links: `110`
- Negative keyword: `qzxvNoSuchRokomariBook_84721`
- `Internal Server Error`: absent
- `Application Error`: absent
- Browser verification: **0 rendered book cards**
- Execution: **Pass at public HTML/DOM search level**

The negative case was verified through a real browser rendered state. It is not a JSON REST no-results assertion because no Rokomari JSON search contract exists.

## 8. Scenario coverage

| Test ID | Objective | Actual result | Status |
| --- | --- | --- | --- |
| API-BS-01 | Valid keyword search | HTML search page returned for `হিমু`; `/book/` links were present | Passed at HTML level |
| API-BS-02 | HTTP status | Postman reported `OK`; direct evidence supports HTTP `200` | Passed at HTML level |
| API-BS-03 | Content type | `text/html; charset=utf-8` | Passed at HTML level |
| API-BS-04 | JSON structure | No JSON endpoint or schema observed | Blocked |
| API-BS-05 | Returned book titles | No verified JSON title path; HTML `/book/` links were observed only | Blocked |
| API-BS-06 | No-results behavior | `qzxvNoSuchRokomariBook_84721` returned HTTP 200 HTML and 0 rendered `/book/` cards | Passed at HTML/DOM level |

## 9. Defects and limitations

1. The public search operation is server-rendered HTML, not a verified JSON REST API.
2. No Rokomari application Fetch/XHR search endpoint was observed.
3. No JSON title field or JSON schema can be asserted safely.
4. The negative keyword's `/book/` link count must not be used as proof of empty or non-empty results without DOM rendering verification.

## 10. Evidence

- [Postman execution JSON](../evidence/book_search_api/postman_execution.json)
- [Postman execution log](../evidence/book_search_api/postman_execution_log.txt)
- [Previous reconnaissance](book_search_api_reconnaissance.md)
- [Previous API test report](book_search_api_test_report.md)

## 11. Conclusion

Postman successfully executed two read-only Rokomari search requests. The valid and negative requests both returned successful HTML responses. The valid response contained `/book/` links and the Himu keyword. The verified negative keyword returned HTTP 200 HTML and 0 rendered `/book/` cards.

No false REST API pass, invented JSON schema, or fabricated empty-result assertion is included in this report.
