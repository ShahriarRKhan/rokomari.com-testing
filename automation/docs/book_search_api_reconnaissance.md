# Rokomari Book Search API Reconnaissance

## Scope

This reconnaissance was limited to ordinary, read-only public search requests for Rokomari.com. It did not submit credentials, create accounts, modify carts or orders, access administrative routes, bypass controls, or send concurrent requests.

## Method

1. Loaded the public Rokomari search URL in a Chromium Playwright browser.
2. Requested `/search?term=<encoded-keyword>` once using the ordinary browser navigation.
3. Recorded browser navigation response metadata and browser `document`, `fetch`, and `xhr` requests.
4. Used `curl.exe` once for a valid keyword and once for the existing distinctive no-results keyword.
5. Compared the final status and `Content-Type` values returned by the public search requests.

## Actual browser observations

| Attribute | Verified observation |
| --- | --- |
| Request URL | `https://www.rokomari.com/search?term=%E0%A6%B9%E0%A6%BF%E0%A6%AE%E0%A7%81` |
| HTTP method | `GET` |
| Query parameter | `term` |
| Request body | None |
| Navigation status | `200` |
| Content-Type | `text/html; charset=utf-8` |
| Response format | Server-rendered HTML |
| Application search XHR/Fetch | No Rokomari application search JSON or XHR endpoint was observed |

The browser request capture also observed Cloudflare challenge/RUM traffic. That traffic is not a Rokomari book-search API and contains no verified book-search response contract.

## Direct GET observations

| Keyword | Final status | Content-Type | Body size | Server error text |
| --- | ---: | --- | ---: | --- |
| `হিমু` | `200` | `text/html; charset=utf-8` | 551542 bytes | Not present |
| `zzzz-no-such-rokomari-book-xyz-2026` | `200` | `text/html; charset=utf-8` | 486374 bytes | Not present |

## JSON/API conclusion

No actual Book Search API endpoint was identified. The observed public search operation is served as an HTML document:

- Search URL: `/search?term=<keyword>`
- Method: `GET`
- Response: `text/html; charset=utf-8`
- No verified JSON collection
- No verified book title JSON path
- No verified JSON empty-result indicator
- No verified application JSON status/structure contract

Therefore, this phase does **not** establish a REST API endpoint suitable for `requests`-based automation.

## Empty-result behavior

The negative keyword returned HTTP `200` with an HTML page and no internal/application error text in the direct response. It was not verified that this response represents a true empty result, because a JSON/API no-results contract was not observed and no DOM-level classification was established during this network-only reconnaissance.

## Limitations

- Cloudflare or browser challenge behavior may affect automated observations.
- Public HTML markup and embedded data can change without notice.
- The browser capture found challenge/RUM requests, not a book-search API.
- Book title extraction from JSON is not possible until a real JSON response is identified.
- HTTP `200` for the negative keyword does not by itself prove an empty-result state.
- A REST API test would require assumption-free evidence of an endpoint, method, parameters, schema, title field, and empty-result behavior.

## Evidence

- Browser page navigation and network metadata: Playwright run performed on 2026-12-06
- Direct valid search response: `HTTP/1.1 200 OK`, `text/html; charset=utf-8`, 551542 response bytes
- Direct negative search response: `HTTP/1.1 200 OK`, `text/html; charset=utf-8`, 486374 response bytes
- Existing verified public search-page evidence: [application_reconnaissance.md](application_reconnaissance.md)
- Existing browser search behavior data: [search_cases.json](../test_data/search_cases.json)

## Phase 2 disposition

**BLOCKED:** Do not implement or execute a REST API test module until an actual Rokomari search API is safely identified and verified. No endpoint or JSON structure has been invented.
