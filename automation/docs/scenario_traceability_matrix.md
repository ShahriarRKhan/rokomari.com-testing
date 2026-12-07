# 46-Scenario Traceability Matrix

| Scenario ID | Scenario title | Feature file | Step definition | Page Object | Implemented | Executed | Result | Evidence | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REG-01 | Register using valid information | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | BLOCKED | - | Live account creation is prohibited; staging/test account required. |
| REG-02 | Register with empty required fields | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Registration UI/fields not verified without state-changing submission. |
| REG-03 | Register with an invalid email format | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Production validation must not be inferred. |
| REG-04 | Register with an invalid or incomplete phone number | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | No approved test environment or phone test data. |
| REG-05 | Register with a password that does not satisfy applicable password rules | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Password rules are not verified. |
| REG-06 | Register with a password that satisfies applicable password rules | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Password rules are not verified. |
| REG-07 | Register using an already-registered email or phone number | `features/registration_login.feature` | `step_definitions/account_safety_steps.py` | - | IMPLEMENTED_AS_BLOCKED_SPEC | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | `reports/report.html` | Safety-only implementation passed; live duplicate-account behavior was not executed. |
| REG-08 | Register with mismatched password and confirmation fields | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | UI support for confirmation fields is unverified. |
| LOG-01 | Log in using valid credentials | `features/registration_login.feature` | `step_definitions/account_safety_steps.py` | - | IMPLEMENTED_AS_BLOCKED_SPEC | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | `reports/report.html` | Safety-only implementation passed; valid authentication was not executed. |
| LOG-02 | Log in using an incorrect password | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Bounded negative authentication attempts require approval. |
| LOG-03 | Log in using an unregistered email or phone number | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Unknown-account behavior is unverified. |
| LOG-04 | Log in with empty credentials | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Login UI is unverified. |
| LOG-05 | Log in with an invalid email or phone-number format | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Login input support is unverified. |
| LOG-06 | Navigate between pages while authenticated | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Requires authenticated test state. |
| LOG-07 | Refresh a page after successful login | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Requires authenticated test state. |
| LOG-08 | Log out from an authenticated account | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Requires authenticated test account. |
| LOG-09 | Attempt to access an authenticated page after logout | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | REQUIRES_AUTHORIZATION | - | Requires authenticated test state. |
| SRCH-01 | Search using an exact book title | `features/search.feature` | `step_definitions/search_steps.py` | `pages/search_page.py` | IMPLEMENTED | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `evidence/run_01/screenshots/SRCH-01_হিমু.png` | Exact title probe used `হিমু` and confirmed matching title text. |
| SRCH-02 | Search using a partial book title | - | - | `pages/search_page.py` | IMPLEMENTED_AS_PROBE | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `evidence/run_01/screenshots/SRCH-02_হিমু.png` | Partial query is observed, but relevance/title-specific assertions were not established. |
| SRCH-03 | Search using an exact author name | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Public author-name search data not fixed. |
| SRCH-04 | Search using a partial author name | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Public author-name search data not fixed. |
| SRCH-05 | Submit an empty search query | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Safe browser behavior must be observed. |
| SRCH-06 | Search using only whitespace | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Safe browser behavior must be observed. |
| SRCH-07 | Search using special characters or unusual input | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Safe browser behavior must be observed. |
| SRCH-08 | Search using a misspelled book title | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Outcome depends on observed search behavior. |
| SRCH-09 | Search using a spelling variation of an author's name | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Outcome depends on observed search behavior. |
| SRCH-10 | Search using a query with no matching results | `features/search.feature` | `step_definitions/search_steps.py` | `pages/search_page.py` | IMPLEMENTED_AS_PROBE | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `evidence/run_01/screenshots/SRCH-10_zzzz-no-such.png` | Synthetic no-result query verified a non-error page; exact empty-state text remains unverified. |
| SRCH-11 | Search using a query with multiple matching results | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Public Himu search was observed but browser execution is pending. |
| SRCH-12 | Search using different letter cases | tests/test_public_search.py | - | `pages/search_page.py` | IMPLEMENTED_AS_PROBE | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `evidence/run_01/screenshots/SRCH-12_Himu.png` | Latin `Himu` probe was executed; case consistency oracle was not established. |
| SRCH-13 | Search using leading or trailing spaces | tests/test_public_search.py | - | `pages/search_page.py` | IMPLEMENTED_AS_PROBE | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `evidence/run_01/screenshots/SRCH-13_  হিমু  .png` | Surrounding-space probe was executed; normalization behavior requires stronger assertions. |
| SRCH-14 | Search using a broad or common keyword | - | - | `pages/search_page.py` | PARTIAL | NOT_IMPLEMENTED | NOT_VERIFIED | - | Ranking/relevance remains subjective. |
| FIL-01 | Apply a valid author filter | `features/author_publisher_filter.feature` | `step_definitions/filter_steps.py` | `pages/filter_page.py` | IMPLEMENTED | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `reports/report.html` | Verified author route `/book/author/14131/agatha-christie` rendered results. |
| FIL-02 | Apply a valid publisher filter | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Publisher controls are observed in fetched HTML, but interaction is unverified. |
| FIL-03 | Select an author associated with multiple available books | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Stable author and result data are unresolved. |
| FIL-04 | Select a publisher associated with multiple available books | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Stable publisher and result data are unresolved. |
| FIL-05 | Apply an author filter that produces no matching books | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | No verified impossible author/filter combination. |
| FIL-06 | Apply a publisher filter that produces no matching books | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | No verified impossible publisher/filter combination. |
| FIL-07 | Apply author and publisher filters together | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Combined-filter support is unverified. |
| FIL-08 | Apply multiple filter selections | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Multiple-selection support is unverified. |
| FIL-09 | Change an already-selected author filter | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Interaction behavior is unverified. |
| FIL-10 | Change an already-selected publisher filter | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Interaction behavior is unverified. |
| FIL-11 | Clear the selected author filter | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Clear control behavior is unverified. |
| FIL-12 | Clear the selected publisher filter | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Clear control behavior is unverified. |
| FIL-13 | Clear all applied filters | - | - | - | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_VERIFIED | - | Reset behavior is unverified. |
| FIL-14 | Apply filters after performing a search | `features/author_publisher_filter.feature` | `step_definitions/filter_steps.py` | `pages/filter_page.py` | IMPLEMENTED | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `reports/report.html` | Verified `/search?term=হিমু&authorIds=1` retained search and author parameters. |
| FIL-15 | Navigate between result pages while filters are active | `features/author_publisher_filter.feature` | `step_definitions/filter_steps.py` | `pages/filter_page.py` | IMPLEMENTED | AUTOMATED_EXECUTED | AUTOMATED_PASSED | `reports/report.html` | Verified author route retained the author and `page=2` parameter. |
