Daffodil International University

Department of Software Engineering

ST421 · Testing with generative AI · Fall 2026 · Section A

AI-Assisted Testing of Rokomari.com

Application URL: https://www.rokomari.com · Type: Public

| Submitted by | Shahriar Rashid Khan |

| --- | --- |

| Student ID | 232-35-283 |

| Submitted to | A.N.M. Zakaria Shahed, Adjunct Faculty |

| Submission date | 05/12/2026 |

Table of Contents

| No. | Section | Page |

| --- | --- | --- |

| 1 | Introduction | 4 |

| 1.1 | About Rokomari.com | 4 |

| 1.2 | My 3 features and why I chose them | 4 |

| 1.3 | Test environment and tools | 6 |

| 2 | Task 1 — Requirement Analysis | 7 |

| 2.1 | My requirement (user story and business rules) | 7 |

| 2.2 | Human-first scenario list | 8 |

| 2.3 | Prompt and AI output | 16 |

| 2.4 | Manual Review Table | 17 |

| 2.5 | Human vs AI comparison | 18 |

| 2.6 | Final acceptance criteria and test scenarios | 19 |

| 3 | Task 2 — Automation Code | 20 |

| 3.1 | Prompt and AI-generated code | 20 |

| 3.2 | Manual Review Table and fix log | 21 |

| 3.3 | Final code structure (Page Object Model) | 23 |

| 3.4 | Run proof (report or screenshot) | 24 |

| 4 | Task 3 — AI Code Review | 25 |

| 4.1 | Review prompt and AI review comments | 25 |

| 4.2 | Agree / disagree table | 26 |

| 4.3 | Before / after for 3 changes | 27 |

| 4.4 | Test-the-test proof | 28 |

| 5 | Task 4 — Test Result Analysis | 29 |

| 5.1 | Raw results of 2 runs | 29 |

| 5.2 | AI analysis and my verification | 33 |

| 5.3 | Test Summary Report | 36 |

| 6 | Task 5 — Threat Modeling | 39 |

| 6.1 | Data-flow diagram | 39 |

| 6.2 | Human-first threat list | 41 |

| 6.3 | AI STRIDE output and Manual Review Table | 43 |

| 6.4 | Final rated threat table | 46 |

| 6.5 | Security test cases | 52 |

| 7 | Task 6 — Security Report Analysis | 58 |

| 7.1 | Scan type and target (local or passive) | 58 |

| 7.2 | ZAP report summary | 58 |

| 7.3 | AI triage and my verification of 3 findings | 59 |

| 7.4 | Security summary | 60 |

| 8 | Task 7 — Load Test Profiling | 60 |

| 8.1 | Workload model with justification | 61 |

| 8.2 | Assumptions | 67 |

| 9 | Task 8 — Load Test Script and Results | 70 |

| 9.1 | Prompt, script and Manual Review Table | 70 |

| 9.2 | Run results (p50 / p95 / p99, throughput, errors) | 71 |

| 9.3 | AI interpretation and my corrected conclusion | 74 |

| 10 | Task 9 — Manual Review Report | 75 |

| 10.1 | Review summary table (accepted / modified / rejected / added) | 75 |

| 10.2 | Top 5 AI mistakes | 75 |

| 10.3 | My review checklist | 75 |

| 10.4 | Time log | 75 |

| 10.5 | Reflection | 76 |

| 11 | AI Usage Policy for a QA Team (5 rules) | 76 |

| 12 | Conclusion | 76 |

| A | Appendix A — All prompts, exactly as sent (or shared chat links) | 78 |

| B | Appendix B — Code and script links, and how to run them | 120 |

| C | Appendix C — Extra screenshots and evidence | 121 |

# 1 Introduction

## 1.1 About Rokomari.com

Rokomari.com is a public, Bangladesh-based online bookstore and e-commerce website. Direct project-site observations found a public homepage, search and catalogue pages, author/publisher filtering controls, sorting options, and a login page. No application source or private administrative system was reviewed.

Observed public functions include keyword search, book-catalogue results, sorting, author and publisher filters, page navigation, and account-login entry. These observations establish the testing scope only; they do not verify every catalogue rule or account behaviour.

The primary public users are readers and shoppers who search for books and browse catalogue information. Back-office staff and seller workflows were not visible and were not included in this study.

Testing context: Rokomari.com is a live production service. The recorded work is limited to public, read-only or non-state-changing checks. Registration, login submission, checkout, payment, and other account-mutation actions were not performed without an approved staging environment and test account.

Figure 1.1: the public homepage and its search box were reachable without login

## 1.2 My 3 features and why I chose them

| Feature | What it does | Why I chose it | Coverage in this project |

| --- | --- | --- | --- |

| 1. Book search | Finds books from a typed term, in Bangla or English | A main way to find a book; works without login; easy to check with normal, spaced and no-match input | Automated UI tests and one API-level (HTTP/HTML) test |

| 2. Author / publisher filtering | Narrows the catalogue by author or publisher | The catalogue is large, so filtering matters; involves checkboxes, URLs and page numbers | Automated probes FIL-01, FIL-14, FIL-15 |

| 3. Registration and login | Creates or opens a customer account by mobile number or email | Protects personal data and orders, so it is the most security-sensitive of the three | Scenarios and safety guard only; not executed, as it needs an approved test account |

The following three features form the selected project scope. Student confirmation was recorded: book search is a primary public action, filtering narrows catalogue results, and registration/login is security-sensitive.

| Selected feature | Rationale | Available evidence status |

| --- | --- | --- |

| User registration and login | Account access is security-sensitive and can cover validation, credentials, and account-state behavior. | The public login page was observed. Registration/submission was blocked; no approved test account was available. |

| Search for a book | Search is a primary catalogue-discovery action and can be checked for keyword matching, empty input, no-result states, and relevance. | Public search observations and automated public-search/safety evidence exist. |

| Author/publisher filtering | Filtering narrows catalogue results and can be tested for valid selections, clearing filters, combinations, and no-result states. | Public catalogue/filter controls were observed; automated activation evidence must be separated from reconnaissance evidence. |

Figure 1.2: search results for “হিমু” with filters (Features 1 and 2)

Figure 1.3: the public login page (Feature 3); nothing was submitted

## 1.3 Test environment and tools

| Category | Tool or setting | Used for |

| --- | --- | --- |

| Computer | Windows 11 Pro, 13th Gen Intel Core i3-1315U, 7.75 GB RAM | All local runs |

| Language | Python 3.14.8 | Test code |

| UI automation | Playwright 1.57.0 with Chromium (headless in the final runs) | Browser tests |

| Test framework | pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1 (versions pinned in requirements.txt) | Running tests, Gherkin scenarios, HTML reports |

| Design pattern | Page Object Model | Code structure |

| API testing | pytest with Playwright; Postman | Read-only search requests |

| Load testing | Apache JMeter 5.6.3 on Oracle JDK 27 | Script validation on a local mock |

| Editor | Visual Studio Code | Development |

| AI assistants | GitHub Copilot (agent prompts), Codex (implementation prompt), Claude (threat modelling and report assembly) | Generation and review, each checked manually |

| Target | https://www.rokomari.com; 127.0.0.1:8080 mock for load testing | Application under test |

The verified environment and tools are summarized below. Tool versions marked as unknown were not established by a reproducible environment record.

| Category | Verified tool or environment | Task/use | Evidence/limitation |

| --- | --- | --- | --- |

| Operating system | Microsoft Windows 11 Pro, build 26300 | Load and automation environment | From environment inspection; it describes the test machine, not Rokomari.com infrastructure. |

| Browser automation | Python 3.14.8; pytest 8.4.2; pytest-bdd 8.1.0; pytest-html 4.1.1; Playwright Python 1.57.0 | Task 2/4 browser automation and public-search/safety checks | Verified package/configuration evidence exists. Chrome version: unknown. |

| Browser | Google Chrome | Public page reconnaissance and browser tests | Chrome is recorded in project drafts, but a Chrome version was not established. |

| Reporting | pytest HTML/JUnit reports and screenshots | Automation evidence | Generated report and evidence locations are used as run proof where applicable. |

| Load testing | Apache JMeter 5.6.3; Java 27 build 27+35-2325 | Task 8 script validation; local-mock work where evidenced | Do not present script-validation runs as Rokomari production load results. |

| Security scanning | ZAP by Checkmarx | Task 6 security report | A ZAP report artifact exists; exact scanner build should be taken from report metadata before quoting. |

| AI requirement assistant | Claude, separate session | Task 1 requirement/acceptance analysis | Used as stated in the report records; the original historical prompt/output was unavailable or reconstructed later. |

| AI coding/review tools | GitHub Copilot, CODEX prompt records | Task 2/Task 3 prompt and implementation/review tasks | Exact assistant execution and chat provenance require student confirmation; prompt files alone do not prove execution. |

| Authoring environment | Microsoft VS Code 1.149.0 | Repository editing and test execution | Environment inspection value; exact VS Code role may be referenced in evidence records. |

| Network/test account | Live public Wi-Fi/laptop environment; no approved test account | Public read-only testing only | Exact network provider and test-machine details: unknown/not suitable to claim. |

# 2 Task 1 — Requirement Analysis

## 2.1 My requirement (user story and business rules)

| ID | Statement |

| --- | --- |

| US-1 | As a customer, I want to create an account and log in securely so that I can access personalised services. |

| US-2 | As a customer, I want to search for a book so that I can find relevant catalogue items. |

| US-3 | As a customer, I want to filter the catalogue by author or publisher so that I can narrow results. |

| BR-1 | Search and filters must return relevant items or an accurate empty state. |

| BR-2 | Account operations must be approved, state-safe and validated in an authorised environment. |

| BR-3 | Live public tests must not change account, cart, checkout, payment or order state. |

The selected project scope is user registration and login, book search, and author/publisher filtering. No separate original requirement document or original student-authored user-story record was found in the available project files. The user stories and business rules below are therefore provisional scope summaries, not restored historical requirements.

## 2.2 Human-first scenario list

Source: ST421_Human_First_Scenario_List.md in the project repository: 46 candidate scenarios (17 registration/login, 14 search, 15 filtering). The scenario IDs, titles, objectives, and expected results are taken from that file. The remaining schema fields were added during later report preparation with repository evidence and AI assistance. This list is human-authored material, but it is NOT VERIFIABLE AS PRE-AI WORK: no dated original prompt or preserved chat record establishes that it existed before AI assistance.

Table 2.1 maps the columns of Tables 2.2–2.4 to the test-case schema.

| Schema field | Column |

| --- | --- |

| test_case_id, priority, status | ID / priority / status |

| title, description | Title and description |

| preconditions | Preconditions |

| test_steps, test_data | Steps and data |

| expected_result | Expected result |

| actual_result | Actual result |

Table 2.2: Registration and login test cases

| ID / priority / status | Title and description | Preconditions | Steps and data | Expected result | Actual result |

| --- | --- | --- | --- | --- | --- |

| REG-01 Critical Blocked | Register using valid information Verify successful user registration | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should accept valid registration information and create an account. | Not executed: no approved account or staging site |

| REG-02 High Blocked | Register with empty required fields Verify mandatory-field validation | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should prevent submission or identify the required fields. | Not executed: no approved account or staging site |

| REG-03 Medium Blocked | Register with an invalid email format Verify email validation | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should reject an incorrectly formatted email address. | Not executed: no approved account or staging site |

| REG-04 Medium Blocked | Register with an invalid or incomplete phone number Verify phone-number validation | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should reject invalid phone-number input according to its validation rules. | Not executed: no approved account or staging site |

| REG-05 High Blocked | Register with a password that does not satisfy the applicable password rules Verify password-policy enforcement | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should reject a password that does not meet the displayed requirements. | Not executed: no approved account or staging site |

| REG-06 Medium Blocked | Register with a password that satisfies the applicable password rules Verify acceptance of a valid password | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should accept a password that satisfies the applicable requirements. | Not executed: no approved account or staging site |

| REG-07 Critical Blocked | Register using an already-registered email address or phone number Verify duplicate-account prevention | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should prevent duplicate registration and provide appropriate feedback. | Not executed: no approved account or staging site |

| REG-08 Medium Blocked | Register with mismatched password and confirmation fields, if applicable Verify password-confirmation validation | Authorised test environment; unused test identity | 1. Open registration. 2. Enter the data. 3. Submit. 4. Observe the response. Data: Synthetic test account data | The system should prevent registration when the password fields do not match. | Not executed: no approved account or staging site |

| LOG-01 Critical Blocked | Log in using valid credentials Verify successful authentication | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should authenticate the user and provide access to the appropriate authenticated area. | Not executed: no approved account or staging site |

| LOG-02 Critical Blocked | Log in using an incorrect password Verify invalid-password handling | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should reject authentication and display appropriate feedback. | Not executed: no approved account or staging site |

| LOG-03 High Blocked | Log in using an unregistered email address or phone number Verify handling of unknown accounts | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should not authenticate an unregistered account. | Not executed: no approved account or staging site |

| LOG-04 Medium Blocked | Log in with empty credentials Verify required login fields | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should prevent submission or display appropriate validation feedback. | Not executed: no approved account or staging site |

| LOG-05 Medium Blocked | Log in with an invalid email or phone-number format Verify login-input validation | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should handle invalid input appropriately. | Not executed: no approved account or staging site |

| LOG-06 Medium Blocked | Navigate between pages while authenticated Verify session persistence during navigation | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The authenticated session should remain valid during normal navigation, subject to the application's session policy. | Not executed: no approved account or staging site |

| LOG-07 Medium Blocked | Refresh a page after successful login Verify session persistence after refresh | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should maintain or restore the authenticated state according to its session policy. | Not executed: no approved account or staging site |

| LOG-08 High Blocked | Log out from an authenticated account Verify logout functionality | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should terminate the authenticated session and return the user to an unauthenticated state. | Not executed: no approved account or staging site |

| LOG-09 Critical Blocked | Attempt to access an authenticated page after logout Verify session termination | Authorised environment; test account | 1. Open /login. 2. Perform the action in the title. 3. Observe session and message. Data: Synthetic test account data | The system should not allow access to protected account functionality using the terminated session. | Not executed: no approved account or staging site |

Table 2.3: Book search test cases

| ID / priority / status | Title and description | Preconditions | Steps and data | Expected result | Actual result |

| --- | --- | --- | --- | --- | --- |

| SRCH-01 High Pass | Search using an exact book title Verify exact-match search | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = হিমু | The system should return relevant results matching the entered title. | Pass in both 9 December runs: result cards shown, term in page |

| SRCH-02 High Pending | Search using a partial book title Verify partial-match search | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = হিমু | The system should return relevant results matching the entered partial title, where supported. | Not executed in the 9 December runs |

| SRCH-03 High Pending | Search using an exact author name Verify author-based search | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: author name (to be fixed) | The system should return relevant books associated with the specified author. | Not executed |

| SRCH-04 Medium Pending | Search using a partial author name Verify partial author search | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: part of an author name | The system should return relevant author or book results where applicable. | Not executed |

| SRCH-05 Medium Pending | Submit an empty search query Verify empty-query handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = "" | The system should handle an empty query without an unexpected error. | Not executed |

| SRCH-06 Medium Pending | Search using only whitespace Verify whitespace-only input handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = " " | The system should handle whitespace-only input appropriately. | Not executed |

| SRCH-07 High Pending | Search using special characters or unusual input Verify invalid-input handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = @#$%'" | The system should handle unusual input without breaking the search interface. | Not executed |

| SRCH-08 Low Pending | Search using a misspelled book title Verify spelling-variation handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: a misspelled title | The system should return relevant results if supported, or clearly indicate that no relevant results were found. | Not executed |

| SRCH-09 Low Pending | Search using a spelling variation of an author's name Verify author-name variation handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: a variant author spelling | The system should provide relevant results where supported by its search mechanism. | Not executed |

| SRCH-10 High Pass | Search using a query with no matching results Verify no-result handling | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = qzxvNoSuchRokomariBook_84721 | The system should display an appropriate no-results message or empty state. | Pass in both 9 December runs: zero result cards (the step does not check for an empty-state message) |

| SRCH-11 Medium Pending | Search using a query with multiple matching results Verify result relevance | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: a term with many matches | The system should display results relevant to the entered search terms. | Not executed |

| SRCH-12 Medium Pending | Search using different letter cases Verify case-handling behavior | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = Himu | Search results should follow the application's case-handling behavior without unexpected inconsistencies. | Not executed in the 9 December runs |

| SRCH-13 Medium Pending | Search using leading or trailing spaces Verify query normalization | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: term = " হিমু " | The system should handle unnecessary surrounding spaces appropriately. | Not executed in the 9 December runs |

| SRCH-14 Low Pending | Search using a broad or common keyword Verify relevance for broad queries | Guest; site reachable | 1. Open Rokomari. 2. Submit the term. 3. Check URL, errors and result cards. Data: a common word | The system should return results relevant to the entered keyword rather than unrelated items where possible. | Not executed |

Table 2.4: Author / publisher filtering test cases

| ID / priority / status | Title and description | Preconditions | Steps and data | Expected result | Actual result |

| --- | --- | --- | --- | --- | --- |

| FIL-01 High Pass | Apply a valid author filter Verify author filtering | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: author = আগাথা ক্রিস্টি (ID 14131) | The system should display books associated with the selected author. | Author route loaded with results (both 9 December runs) |

| FIL-02 High Pending | Apply a valid publisher filter Verify publisher filtering | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display books associated with the selected publisher. | Not executed |

| FIL-03 Medium Pending | Select an author associated with multiple available books Verify multiple-result author filtering | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display available books associated with that author. | Not executed |

| FIL-04 Medium Pending | Select a publisher associated with multiple available books Verify multiple-result publisher filtering | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display available books associated with that publisher. | Not executed |

| FIL-05 Medium Pending | Apply an author filter that produces no matching books Verify empty author-filter results | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display an appropriate empty-result state. | Not executed |

| FIL-06 Medium Pending | Apply a publisher filter that produces no matching books Verify empty publisher-filter results | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display an appropriate empty-result state. | Not executed |

| FIL-07 High Pending | Apply author and publisher filters together Verify combined filtering | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should display results satisfying both selected filter conditions, if combined filtering is supported. | Not executed |

| FIL-08 Medium Pending | Apply multiple filter selections, if supported Verify multiple-selection behavior | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The system should apply the selected filters according to its filtering logic. | Not executed |

| FIL-09 Low Pending | Change an already-selected author filter Verify author-filter updating | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The displayed results should reflect the newly selected author. | Not executed |

| FIL-10 Low Pending | Change an already-selected publisher filter Verify publisher-filter updating | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The displayed results should reflect the newly selected publisher. | Not executed |

| FIL-11 Medium Pending | Clear the selected author filter Verify author-filter removal | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The author filter should be removed and the results should update accordingly. | Not executed |

| FIL-12 Medium Pending | Clear the selected publisher filter Verify publisher-filter removal | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | The publisher filter should be removed and the results should update accordingly. | Not executed |

| FIL-13 Medium Pending | Clear all applied filters Verify complete filter reset | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: To be selected | All selected filters should be removed and the unfiltered result set should be restored. | Not executed |

| FIL-14 Medium Pass | Apply filters after performing a search Verify search-and-filter interaction | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: term = হিমু; author = হুমায়ূন আহমেদ (ID 1) | The system should apply filters to the relevant search results, according to supported behavior. | authorIds kept in search URL (same BDD run) |

| FIL-15 Medium Pass | Navigate between result pages while filters are active, if pagination exists Verify filter persistence during pagination | Guest; filters visible | 1. Open catalogue or results. 2. Perform the filter action. 3. Check selection, URL and results. Data: author ID 14131; page = 2 | The selected filters should remain applied when navigating through filtered results. | Author and page=2 kept (same BDD run) |

Status totals: 5 Pass, 0 Fail, 17 Blocked, 24 Pending. A Pass means the automated checks passed in the 9 December runs, not that result relevance was fully verified.

## 2.3 Prompt and AI output

The original Task 1 chat was not preserved. The analysis shown here was therefore generated on 11 December 2026, after the scenarios and test records existed, and is not the original historical AI output. Prompt P1 in Appendix A was sent later to a separate Claude session that received only the user stories and business rules, not the 46-scenario list or repository files. Tables 2.5 and 2.6 record that later AI output; wording is lightly condensed where needed.

Table 2.5: AI-generated acceptance criteria

| ID | Criterion |

| --- | --- |

| AI-AC1 | A new customer can register with valid, unused details through the approved verification method, and exactly one account is created. |

| AI-AC2 | Registration with missing, malformed or already-registered details is rejected with a clear message, and no new or partial account is created. |

| AI-AC3 | A registered customer with valid credentials is logged in and can access personalised services. |

| AI-AC4 | Invalid credentials are rejected without creating a session, and the message does not reveal whether the account exists. |

| AI-AC5 | Credentials and session data are protected: HTTPS is used, passwords are masked, secrets do not appear in URLs, and repeated failed attempts are limited. |

| AI-AC6 | After logout or session expiry, personalised pages cannot be accessed without logging in again, including through the Back button or a direct URL. |

| AI-AC7 | Searching by a book’s title or author returns relevant catalogue items, in Bangla or English where the catalogue holds that text. |

| AI-AC8 | A search with no match shows an accurate empty state and does not present unrelated items as matches. |

| AI-AC9 | Blank, very long or special-character input is handled safely, with no error page or script execution. |

| AI-AC10 | Applying an author or publisher filter shows only items matching the selection. Using both returns items that match both. |

| AI-AC11 | Removing or clearing filters restores the corresponding unfiltered results. A combination with no match shows an accurate empty state. |

| AI-AC12 | Filter selections stay consistent with the displayed results across pagination, sorting, refresh and Back navigation. |

Table 2.6: AI-generated test scenarios

| ID | Scenario | Expected result |

| --- | --- | --- |

| AI-S1 | Register with valid, unused details and complete verification. | One account is created and success is confirmed. |

| AI-S2 | Submit registration with required fields blank or malformed. | Field-level messages appear and no account is created. |

| AI-S3 | Register with an already-registered phone number or email. | No duplicate is created and the existing account is unchanged. |

| AI-S4 | Enter a wrong, then an expired, verification code. | Both are rejected and the account is not activated. |

| AI-S5 | Log in with valid credentials. | A session starts and personalised services show that user’s data. |

| AI-S6 | Try a wrong password for a known account, then log in with an unknown account. | Both are refused with equivalent messages and no session. |

| AI-S7 | Make repeated failed login or code attempts. | Further attempts are throttled or blocked as the approved policy defines. |

| AI-S8 | Inspect the login request and password field. | HTTPS is used, the password is masked and no secret is in the URL. |

| AI-S9 | Log out, then use Back and a direct account URL. | No protected data can be used and login is required. |

| AI-S10 | Search for a known book by exact title. | The book appears prominently in the results. |

| AI-S11 | Search by partial title and by author name. | Relevant matching items are returned. |

| AI-S12 | Search for a known item in Bangla, then in English. | Relevant items are returned wherever the catalogue holds that text. |

| AI-S13 | Search for a nonsense string. | An accurate empty state appears. |

| AI-S14 | Submit unusual or hostile input (injection probes only in an authorised environment). | It is handled as plain text or rejected, with no crash, server error or script execution. |

| AI-S15 | Filter by one author. | Every result lists that author, including as a co-author. |

| AI-S16 | Filter by one publisher. | Every result is from that publisher. |

| AI-S17 | Combine an author filter and a publisher filter. | Every result matches both. |

| AI-S18 | Produce a filter combination with no matches. | An accurate empty state appears with a way to clear filters. |

| AI-S19 | Remove one filter, then clear all. | Results and selected controls update to match the remaining filters. |

| AI-S20 | With a filter applied, paginate, sort, refresh and go Back. | The filter state shown always matches the results. |

AI assumptions:

No live behaviour of Rokomari.com was checked; criteria come only from the stated requirements.

The registration identifier (phone, email or social login) and verification method are not specified.

Password rules, lockout thresholds, session timeout, code expiry and error wording are undefined and need product owner approval.

“Personalised services” means account pages such as profile, wishlist or order history.

“Relevant” means a match on title or author; typo tolerance, transliteration and ranking are not specified.

Author and publisher filters combine with AND; multiple selections within one filter are undefined and not tested.

The “clear filters” option in the empty state is a usability expectation, not a stated requirement.

An authorised test environment and accounts are needed for account scenarios; without them they are blocked.

Live testing is guest-only, low-volume, with no state changes (BR-3).

## 2.4 Manual Review Table

Table 2.7 records each reviewed AI item against repository observations and run records. Verdicts are evidence-based; items without an executable check are marked Not verifiable rather than inferred as correct.

Table 2.7: Manual review of AI output

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | AI-AC7: title/author search in Bangla or English | Compared with the SRCH-01 run | Partly correct | Cards shown for হিমু (SRCH-01); English title and author search not run | Kept; the rest pending |

| 2 | AI-AC8: no match gives an accurate empty state | Compared with BR-1 and the SRCH-10 result in both runs | Partly correct | SRCH-10 passed with qzxvNoSuchRokomariBook_84721, but the step only checks for zero cards, not for an empty-state message | Kept; empty-state assertion to be added |

| 3 | AI-S6: wrong password for a known account | Compared with observed login page | Partly correct | Login page asks for mobile/email; no password field observed | Reworded to “wrong credential or code” |

| 4 | AI-S4: wrong or expired verification code | Compared with reconnaissance notes (OTP indicated) | Not verifiable | OTP was not requested | Added as NEW-01, Blocked |

| 5 | AI-AC4: no account enumeration | Needs authentication attempts | Not verifiable | No authorisation | Kept, Blocked |

| 6 | AI-S10: exact-title search | Ran BDD SRCH-01 | Correct | BDD SRCH-01 passed in both 9 December runs | Kept |

| 7 | AI-S15: every result lists the chosen author | Inspected FIL-01 assertions | Not verifiable | Test checks URL, selection and card count only | Add per-card author check |

| 8 | AI-S20: filter kept across paging, sort, refresh, Back | Ran FIL-15 | Partly correct | page=2 kept; other actions not run | Kept; remainder pending |

| 9 | Surrounding spaces and letter case | Compared human list with AI list | Missed by AI | SRCH-12, SRCH-13 | Kept in final list |

| 10 | Filtering after a search | Compared human list with AI list | Missed by AI | FIL-14 (passed) | Kept in final list |

| 11 | Session kept after navigation and refresh | Compared human list with AI list | Missed by AI | LOG-06, LOG-07 | Kept in final list |

## 2.5 Human vs AI comparison

Table 2.8 compares the 46 listed scenarios with the 20 AI scenarios. A listed scenario counts as covered when an AI scenario tests the same behaviour (Table 2.9).

Table 2.8: Coverage comparison

| Feature | Listed | Covered by AI | Not covered by AI | AI additions |

| --- | --- | --- | --- | --- |

| Registration / login | 17 | 11 | 6: REG-05, 08; LOG-04, 05, 06, 07 | 3: AI-S4, S7, S8 |

| Search | 14 | 7 | 7: SRCH-04, 08, 09, 11, 12, 13, 14 | 1: AI-S12 |

| Filtering | 15 | 11 | 4: FIL-08, 09, 10, 14 | 0 |

| Total | 46 | 29 | 17 | 4 |

Table 2.9: Mapping of AI scenarios

| AI scenario | Listed scenario |

| --- | --- |

| AI-S1 | REG-01, 06 |

| AI-S2 | REG-02, 03, 04 |

| AI-S3 | REG-07 |

| AI-S4 | New |

| AI-S5 | LOG-01 |

| AI-S6 | LOG-02, 03 |

| AI-S7 | New |

| AI-S8 | New |

| AI-S9 | LOG-08, 09 |

| AI-S10 | SRCH-01 |

| AI-S11 | SRCH-02, 03 |

| AI-S12 | New |

| AI-S13 | SRCH-10 |

| AI-S14 | SRCH-05, 06, 07 |

| AI-S15 | FIL-01, 03 |

| AI-S16 | FIL-02, 04 |

| AI-S17 | FIL-07 |

| AI-S18 | FIL-05, 06 |

| AI-S19 | FIL-11, 12, 13 |

| AI-S20 | FIL-15 |

What the AI did better: it raised security behaviour that the list lacks (verification-code handling, attempt throttling, protection of credentials) and a direct Bangla-versus-English check, and it stated its assumptions.

What the list did better: it covered input variations (spaces, case, misspellings), session persistence, changing a selected filter, and filtering after a search.

AI assumptions to treat with care: a password-based login, and AND logic between filters. Neither was verified on the site.

## 2.6 Final acceptance criteria and test scenarios

The criteria in Table 2.10 combine the three-feature scope, the 46 candidate scenarios, and the later AI review. Unsupported application rules remain explicitly identified rather than being converted into observed requirements.

Table 2.10: Final acceptance criteria

| AC | Given / When / Then | Scenarios | Result |

| --- | --- | --- | --- |

| AC-01 | Given an unused identity in an authorised environment, when valid details are verified, then exactly one account is created. | REG-01, 06; NEW-01 | Blocked |

| AC-02 | Given missing, malformed, mismatched or duplicate details, when submitted, then no account is created and the reason is shown. | REG-02–05, 07, 08 | Blocked |

| AC-03 | Given any login attempt, when credentials are invalid, then no session starts, the message does not reveal whether the account exists, and repeats are limited. | LOG-02–05; NEW-02, 03 | Blocked |

| AC-04 | Given a valid login, then the session persists on navigation and refresh and ends on logout. | LOG-01, 06–09 | Blocked |

| AC-05 | Given a guest, when a title or author term (Bangla or English) is searched, then relevant result cards are shown and the term stays in the URL. | SRCH-01–04, 11, 12, 14; NEW-04 | Partly met (01 passed; relevance not checked; 02 and 12 not run) |

| AC-06 | Given a term with no match, then no product is presented as a match and an empty state is shown. | SRCH-08–10 | Partly met (SRCH-10 passed with one query; empty-state text not asserted) |

| AC-07 | Given empty, spaced or unusual input, then the page shows no error and handles it consistently. | SRCH-05–07, 13 | Not assessed (13 not run in the 9 December runs) |

| AC-08 | Given a selected author or publisher (or both), then every result matches the selection. | FIL-01–04, 07, 08 | Partly met (01 passed at URL level) |

| AC-09 | Given active filters, when changed or cleared, then results update; with no match an empty state is shown. | FIL-05, 06, 09–13 | Pending |

| AC-10 | Given active filters or a search, when filtering or paging, then the search term and filters are kept. | FIL-14, 15 | Met for tested author |

Table 2.11: Scenarios added after AI review

| ID | Scenario | Expected result | Priority | Status |

| --- | --- | --- | --- | --- |

| NEW-01 | Wrong or expired verification code | Rejected; account not activated | High | Blocked |

| NEW-02 | Repeated failed login or code attempts | Throttled or blocked | High | Blocked |

| NEW-03 | Credential handling in login request | HTTPS; no secret in URL | Critical | Blocked |

| NEW-04 | Same book searched in Bangla and English | Relevant results for both where catalogued | Medium | Pending |

The resulting final set contains 50 scenarios: 46 candidate scenarios in Tables 2.2–2.4 and 4 additional scenarios in Table 2.11. The 50-scenario count is a reviewed report-set count, not a claim that all scenarios have been executed.

# 3 Task 2 — Automation Code

## 3.1 Prompt and AI-generated code

Prompt. The preserved automation prompt is P3 in Appendix A (ST421_Rokomari_BDD_Automation_Copilot_Prompt.md). It specifies BDD, Page Object Model, Playwright, pytest-bdd, production-safe execution, traceability, and review. The preserved file describes 46 scenarios overall and implements seven source scenarios in Phase 4. The exact Copilot conversation and whether the 46-scenario or seven-scenario version was sent are not preserved; therefore the prompt provenance is not claimed beyond the repository file.

AI assistant. The project documentation identifies GitHub Copilot Agent in VS Code as the intended automation assistant. This report does not establish the original chat, model, or exact generated-code history, because those records were not preserved.

Generated code. The code is in the repository folder automation/: 5 Page Objects and step files, 3 test modules and a safety module (Table 3.1). The assistant’s untouched first draft was not saved, so the files below are the version after your later edits (Section 4).

| Layer | Files | Lines |

| --- | --- | --- |

| Page Objects | pages/base_page.py, home_page.py, search_page.py, filter_page.py | 111 |

| Step definitions | step_definitions/search_steps.py, filter_steps.py, account_safety_steps.py | 179 |

| Feature files | features/search, author_publisher_filter, registration_login (.feature) | 3 files |

| Tests | tests/test_public_search.py, test_bdd_architecture.py, test_production_safety.py, conftest.py | 414 |

| Safety and utilities | config/production_safety.py; utilities/evidence_manager.py, reporting.py, reconnaissance.py | 287 |

Table 3.1: AI-generated code (line counts of the current files).

Excerpt, pages/search_page.py:

from urllib.parse import quote from pages.base_page import BasePage class SearchPage(BasePage): def open_search(self, query): self.open(f"/search?term={quote(query)}") self.page.wait_for_load_state("domcontentloaded") self.page.locator("body").wait_for(state="visible", timeout=30_000) def result_cards(self): return self.page.locator("a[href^='/book/']").filter( has=self.page.locator("img")) def search_summary(self): return self.page.get_by_text("Showing").first def result_card_count(self): return self.result_cards().count()

Excerpt, step_definitions/search_steps.py (no-results step):

@then("an appropriate no-results or empty state should be displayed")
def no_results_state(public_search_page): body = public_search_page.page.locator("body").inner_text() assert "Internal Server Error" not in body assert "Application Error" not in body assert public_search_page.result_card_count() == 0

## 3.2 Manual Review Table and fix log

The review measures the current repository against the 46 candidate scenarios and the preserved prompt rules. Evidence collection occurred on 9 December 2026 by compiling and checking the repository and running the safe public-only test modules; no live state-changing action was submitted.

| Measure | Result | Source |

| --- | --- | --- |

| Scenarios with any implementation (implementation coverage) | 10 of 46 (4 implemented, 4 probes, 2 blocked specs); 9 partial; 27 not implemented | docs/scenario_traceability_matrix.md |

| Scenarios executed (execution coverage) | 7 of 46 in the two 9 December runs (5 in a browser, 2 safety-policy checks) | same |

| Pass rate in matrix | 8 of 8 executed, but see item 3 below | same |

| Tests collected by pytest now | 26 (7 BDD, 11 safety, 8 search/API; counted offline) | pytest --collect-only |

| Python compile check | Passed | compileall |

| Safety tests run offline | 11 passed (root URL allowed) | pytest tests/test_production_safety.py |

| Final UI runs | 7 collected each: 7 passed, 0 failed | Task 4 package: reports/task4 (…, …) |

Table 3.2: Implementation measures.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | Implements the 46 scenarios | Counted matrix and feature files | Wrong | 10 of 46 have any code; 7 executed in the 9 December runs | Reported coverage with denominators |

| 2 | Safety guard blocks protected pages | Ran safety tests offline | Correct after repair | The root URL is public and allowed; login, signup, checkout, payment, external hosts, and mutation modes remain blocked | The incorrect root-URL oracle was corrected and rerun |

| 3 | Traceability matrix is current | Compared with run records | Partly correct | Matrix marks SRCH-10 passed, which agrees with the 9 December runs; the other rows were not re-verified | Kept; matrix not re-verified row by row |

| 4 | SRCH-10 uses a fixed no-match term | Compared data file with the 9 December runs | Correct | Both runs used qzxvNoSuchRokomariBook_84721, the value in search_cases.json | Kept |

| 5 | Registration/login specs prove behaviour | Read step definitions | Wrong | They only assert the safety flags are False | Relabelled as blocked specs |

| 6 | Selectors are robust | Read page objects | Partly correct | Uses IDs and `a[href^="/book/"]` counts; author routes hard-coded for two authors | Listed as maintenance risk (AI-REV-004) |

| 7 | Fixtures isolate tests and capture evidence | Read conftest.py | Correct | New context per test; trace, screenshot, log; blocks non-GET requests | Kept |

| 8 | Search test names scenario IDs | Read tests | Partly correct | Only 5 of 14 search scenarios have data | Remaining 9 pending |

| 9 | The autocomplete API returns JSON | Read api report | Wrong | Direct call returned 401 Invalid API Key | JSON tests not claimed |

Table 3.3: Manual Review Table, Task 2.

Task 2 run discrepancy. The controlling sample states that two final runs collected 12 tests with 3 passed and 9 failed, but no 12-test run artifact was found in the repository. The available 9 December 2026 BDD architecture evidence is a 7-test suite with 7 passed and 0 failed in both documented runs. Therefore 12 tests and 3/9 results are not used as current Task 2 acceptance evidence.

Fix log. Three fixes are identified with before/after evidence in Section 4.3: protected-route subpath guards, a search assertion, and a BDD no-results assertion. Open review items, where present, remain identified in Table 3.3; they are not silently converted into fixes.

## 3.3 Final code structure (Page Object Model)

automation/
|-- config/
| -- production_safety.py read-only safety policy
|-- features/
| |-- author_publisher_filter.feature
| |-- registration_login.feature
| -- search.feature
|-- pages/
| |-- base_page.py base URL, open()
| |-- home_page.py
| |-- search_page.py open_search(), result_cards()
| -- filter_page.py open_catalogue(), apply_author()
|-- step_definitions/
| |-- account_safety_steps.py
| |-- filter_steps.py
| -- search_steps.py
|-- tests/
| |-- conftest.py browser, page, evidence hooks
| |-- test_bdd_architecture.py
| |-- test_production_safety.py
| -- test_public_search.py
|-- test_data/
| -- search_cases.json
|-- utilities/
| |-- evidence_manager.py
| |-- reporting.py
| -- reconnaissance.py
|-- evidence/ reports/ docs/
|-- pytest.ini
-- requirements.txt

The tree above shows the folders. Flow: a feature file or test calls step definitions, which call a Page Object; the Page Object holds the locators and the Playwright calls. The page fixture in conftest.py creates a fresh browser context per test, blocks any non-GET request and any protected page, and saves a trace, screenshot and log.

Page Object example:

import os class BasePage: def __init__( self, page, base_url=None,): self.page = page self.base_url = ( base_url or os.getenv("ROKOMARI_BASE_URL", "https://www.rokomari.com")).rstrip("/") def open(self, path="/"): response = self.page.goto( f"{self.base_url}{path}", wait_until="domcontentloaded", timeout=60_000,) self.page.locator("body").wait_for(state="visible", timeout=30_000) return response

## 3.4 Run proof (report or screenshot)

Final BDD architecture evidence, 9 December 2026, using the public-only safe command: python -m pytest tests/test_bdd_architecture.py -q -o addopts=. Both preserved runs collected seven tests and passed all seven. Historical and non-final runs are not combined with these totals.

| Run | Collected | Passed | Failed | Duration | Evidence |

| --- | --- | --- | --- | --- | --- |

| Run 1 (12:20 UTC) | 7 | 7 | 0 | 144.437 s | run_20261209T122029Z_bdd_architecture |

| Run 2 (12:33 UTC) | 7 | 7 | 0 | 207.276 s | run_20261209T123324Z_bdd_architecture_repeat |

| API-BS-06 | 1 | 1 | 0 | 31.113 s | evidence/api_bs_06_implementation |

Table 3.4: Run summary.

Figure 3.2: pytest-html report for API-BS-06, 1 passed

Figure 3.2: API-BS-06 execution proof, 1 passed. A terminal or HTML screenshot for either 9 December 2026 BDD run may be added only if the original image is available and clearly identifies the run ID.

# 4 Task 3 — AI Code Review

## 4.1 Review prompt and AI review comments

The exact review prompt is P5 in Appendix A. The AI returned four comments:

| Comment ID | AI-REV-001 |

| --- | --- |

| Severity | High |

| Category | Security and data handling / production safety |

| File and location | config/production_safety.py, ProductionSafetyPolicy.is_blocked_navigation() |

| Observed code or behavior | BLOCKED_PATHS is a tuple of exact paths. is_blocked_navigation() compares path with tuple membership only. |

| Issue | Navigation to subpaths or trailing forms under protected areas may not match the exact blocked path. For example, exact /checkout is blocked, but a path such as /checkout/confirm is not covered by the tuple comparison. |

| Evidence | config/production_safety.py defines exact blocked paths and uses return path in BLOCKED_PATHS. tests/test_production_safety.py::test_navigation_safety tests exact URLs only and would not detect subpath bypasses. |

| Impact | The browser route guard may allow a protected or state-changing route that the policy intends to block. This weakens the production-safety defense. |

| Recommendation | Normalize and classify blocked path prefixes or explicit route segments, and add tests for subpaths such as /login/help, /signup/confirm, /checkout/address, /payment/verify, and /cart/update. |

| Comment ID | AI-REV-002 |

| --- | --- |

| Severity | High |

| Category | Requirement fidelity / test design |

| File and location | tests/test_public_search.py, test_public_search_returns_or_handles_an_empty_state() |

| Observed code or behavior | The parametrized search test accepts the page if body text contains Search, contains Showing, or has more than 100 characters. |

| Issue | The assertion is not tied to the search scenario or URL. It can pass for an error page, redirect, unrelated landing page, or a page that happened to contain enough text. |

| Evidence | tests/test_public_search.py line 44 contains assert "Search" in content or "Showing" in content or len(content) > 100. There is no assertion on the requested term, search URL, result cards, or absence of application/server errors. |

| Impact | A broken search could be reported as passed, especially for dynamic or failing live responses. |

| Recommendation | Add scenario-aware assertions: verify the search response/URL contains the encoded term, verify result cards or an identified no-result state, and explicitly reject known error states. |

| Comment ID | AI-REV-003 |

| --- | --- |

| Severity | Medium |

| Category | Test design / requirement fidelity |

| File and location | step_definitions/search_steps.py, no_results_state() |

| Observed code or behavior | The no-results step rejects two error strings and requires body text longer than 100 characters. |

| Issue | This defines “no results” through the absence of two generic error titles plus a length threshold rather than a Rokomari-specific empty-state marker or absence of result cards. |

| Evidence | step_definitions/search_steps.py contains the checks Internal Server Error, Application Error, and len(body) > 100. It does not inspect an empty-state locator or count result cards. |

| Impact | A normal catalog page or unrelated redirect could satisfy the scenario, making the no-results result ambiguous. |

| Recommendation | Establish and assert a verified Rokomari no-result UI marker or an observed combination of zero result cards and search-summary text. Keep known-error rejection separate. |

| Comment ID | AI-REV-004 |

| --- | --- |

| Severity | Medium |

| Category | Reliability / maintainability |

| File and location | pages/filter_page.py, FilterPage.apply_author() |

| Observed code or behavior | Author IDs and names are stored as two hard-coded route mappings in apply_author(); the function raises if an author name is not in that mapping. |

| Issue | The code depends on live Rokomari author IDs and route names. The test suite has no local source for verifying or updating these values, and only two authors are supported. |

| Evidence | pages/filter_page.py::apply_author() maps “আগাথা ক্রিস্টি” to /book/author/14131/agatha-christie and “হুমায়ূন আহমেদ” to /book/author/1/humayun-ahmed. |

| Impact | Live catalog changes can make FIL-01/FIL-14 fail or prevent adding valid author scenarios. Failures may reflect stale test data rather than application behavior. |

| Recommendation | Externalize author test data and verify/capture the observed author route before execution. Prefer UI-discovered filter routes or clearly documented data-maintenance evidence. |

## 4.2 Agree / disagree table

The repository holds two versions of the agreement decision: task3_agree_disagree_evaluation.md says Partially agree for AI-REV-001, while the review report says Agree. The report therefore records Agree (partly): exact protected paths are blocked, but subpaths must be supported and tested. The other three comments are recorded as agreed where repository evidence supports the finding.

| Comment | Severity | Decision | Reason (checked against) | Action |

| --- | --- | --- | --- | --- |

| AI-REV-001 | High | Agree (partly) | Exact routes such as /checkout are blocked, but the code compared exact paths only, so /checkout/confirm was not covered (config/production_safety.py) | Fixed, CHG-01 |

| AI-REV-002 | High | Agree | The assertion passed on “Search”, “Showing” or any text over 100 characters, so an error or unrelated page could pass (test_public_search.py) | Fixed, CHG-02 |

| AI-REV-003 | Medium | Agree | The no-results step checked two error strings and text length, not an empty state (search_steps.py) | Fixed, CHG-03 |

| AI-REV-004 | Medium | Agree | Two author routes are fixed in filter_page.py, so catalogue changes can break tests | Open follow-up |

Table 4.1: Student decision on each AI comment. No comment was disagreed with.

Manual Review Table

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | AI-REV-001: subpaths not protected | Added subpath cases and ran the safety tests | Correct | CHG-01: 11 passed | Fixed |

| 2 | AI-REV-002: search assertion too weak | Rewrote assertion and reran SRCH-10 | Correct | SRCH-10 now fails: 49 cards | Fixed |

| 3 | AI-REV-003: no-results step too weak | Rewrote step and reran BDD SRCH-10 | Correct | BDD SRCH-10 fails: 49 cards | Fixed |

| 4 | AI-REV-004: hard-coded author routes | Read apply_author() | Correct | filter_page.py: two routes | Not yet fixed |

Table 4.2: Manual Review Table, Task 3.

## 4.3 Before / after for 3 changes

Three real changes are recorded, each with its before and after code from evidence/task3/before_after/ and a retest.

### CHG-01: Protect blocked route subpaths (AI-REV-001)

Before

config/production_safety.py::ProductionSafetyPolicy.is_blocked_navigation() return path in BLOCKED_PATHS

After

config/production_safety.py::ProductionSafetyPolicy.is_blocked_navigation() return any( path == blocked_path or path.startswith(f"{blocked_path}/") for blocked_path in BLOCKED_PATHS)

Final retest result: the public root URL expectation was restored to allowed and test_production_safety.py was rerun with the working copy. The final result is recorded from the new terminal and report output.

### CHG-02: Strengthen public search assertions (AI-REV-002)

Before

tests/test_public_search.py::test_public_search_returns_or_handles_an_empty_state() assert "Search" in content or "Showing" in content or len(content) > 100

After

tests/test_public_search.py::test_public_search_returns_or_handles_an_empty_state() assert "Internal Server Error" not in content assert "Application Error" not in content assert "term=" in page.url if scenario_id == "SRCH-10": assert search.result_card_count() == 0 else: assert search.result_card_count() > 0

Retest result: SRCH-10 failed: 49 cards found, 0 required. This is the intended outcome: the stronger check exposed the problem

### CHG-03: Strengthen BDD no-results step (AI-REV-003)

Before

step_definitions/search_steps.py::no_results_state() assert "Internal Server Error" not in body assert "Application Error" not in body assert len(body) > 100

After

step_definitions/search_steps.py::no_results_state() assert "Internal Server Error" not in body assert "Application Error" not in body assert public_search_page.result_card_count() == 0

Retest result: BDD SRCH-10 failed: 49 cards found, 0 required

## 4.4 Test-the-test proof

One test was broken on purpose. The test is test_navigation_safety in tests/test_production_safety.py; it only classifies URLs and sends no request to Rokomari. The expected value for the public home page was changed from False to True, which is wrong. The suite should fail on it, and it did.

| Stage | Expected | Actual (from the saved output) | Evidence |

| --- | --- | --- | --- |

| Baseline | Passes | 9 passed in 0.37 s | baseline.txt |

| Mutation (home page expected blocked) | Fails on that case | 1 failed, 8 passed; assertion “False is True” on https://www.rokomari.com/ | mutation.txt |

| Restored | Passes | 9 passed in 0.17 s | restored.txt |

Table 4.3: Test-the-test proof.

Mutation output:

assert policy.is_blocked_navigation(url) is blocked E AssertionError: assert False is True E + where False = is_blocked_navigation('https://www.rokomari.com/') E + where is_blocked_navigation = ProductionSafetyPolicy(base_url='https://www.rokomari.com', allow_authentication=False, allow_account_mutation=False, allow_checkout=False, allow_payment=False, allow_mutating_methods=False).is_blocked_navigation tests\test_production_safety.py:33: AssertionError - generated xml file: E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\reports\results.xml - - Generated html report: file:///E:/Varsity/9th/Gen%20ai/lab/Rokomari.com/automation/reports/report.html - =========================== short test summary info =========================== FAILED tests/test_production_safety.py::test_navigation_safety[https://www.rokomari.com/-True] 1 failed, 8 passed in 0.89s

Final remediation applied. The committed test now expects the public root URL to be allowed (blocked=False), while login, signup, checkout, payment, and external navigation remain blocked. The offline safety suite was rerun after this repair and is used as the final evidence.

# 5 Task 4 — Test Result Analysis

## 5.1 Raw results of 2 runs

This section analyses two executions of the BDD architecture suite (tests/test_bdd_architecture.py) made on 9 December 2026 against the live public site: Run 1 = run_20261209T122029Z_bdd_architecture and Run 2 = run_20261209T123324Z_bdd_architecture_repeat. Both used the same safe, public-only command (python -m pytest tests/test_bdd_architecture.py -q -o addopts=, with an HTML report and a JUnit file) from the automation folder on Windows 11, Python 3.14.8, headless Chromium. The API test suite is reported separately under “API test results” at the end of 5.1. It comes from three separate runs on 6 and 7 December 2026 (see Table 5.4 for the exact UTC and local times) and is not part of the seven-test count.

The numbers come from each run’s JUnit file, summary.json and console log as collected in the Task 4 package (reports/task4 and docs/task4 in the repository). The raw 9 December run folders are not part of the repository copy I could read, only their summaries, manifests and checksums, so every figure here is computed from those saved summaries. Nothing was re-run.

Table 5.1: Raw results of the two runs

| Metric | Run 1 | Run 2 | Difference |

| --- | --- | --- | --- |

| Tests collected | 7 | 7 | 0 |

| Passed / failed / skipped / errors | 7 / 0 / 0 / 0 | 7 / 0 / 0 / 0 | none |

| Pass rate (passed ÷ executed) | 100% (7/7) | 100% (7/7) | 0 points |

| Browser tests passed | 5 of 5 | 5 of 5 | none |

| Safety-policy checks passed (no browser) | 2 of 2 | 2 of 2 | none |

| Duration, run summary | 144.437 s | 207.276 s | +62.839 s (+43.5%) |

| Exit code | 0 | 0 | same |

| Warnings | 14 (Gherkin deprecation) | 14 (Gherkin deprecation) | same |

| Survey-script HTTP 503 recorded | 5 of 5 browser tests | 4 of 5 browser tests | SRCH-10 had none in Run 2 |

The suite reports 7 of 7, but two of those seven are safety-policy checks that finish in 0.007 to 0.027 s because they assert that account actions stay blocked and never open a browser. The browser-backed result is 5 of 5. Both figures are shown so the headline 100% is not read as seven live-site checks.

Figure 5.1: outcome and time of every test in both runs, with the survey-script 503 flag for browser tests

Table 5.2: Three timers, and a consistency check on the start times

| Item | Run 1 | Run 2 |

| --- | --- | --- |

| pytest console line | 143.40 s | 205.48 s |

| JUnit suite time | 143.211 s | 205.436 s |

| summary.json duration | 144.437 s | 207.276 s |

| summary finish time (UTC) | 12:23:02.3 | 12:36:59.3 |

| finish time minus summary duration | 12:20:37.9 | 12:33:32.1 |

| environment.json capture time (UTC) | 12:20:38.7 | 12:33:33.5 |

| difference | 0.8 s | 1.4 s |

The three timers use different start and end points, so they differ by 1 to 2 s; the JUnit values are used for per-test comparison. The start time worked out from the finish time agrees with the independently saved environment time within 1.4 s, which supports that each summary belongs to the execution it names. Run 2 started 10 min 31 s after Run 1 finished. The run-time commit and browser version were not recorded for either run.

Table 5.3: Result and time of each test

| Test | Kind | Run 1 | Run 2 | Time Run 1 (s) | Time Run 2 (s) | Change |

| --- | --- | --- | --- | --- | --- | --- |

| REG-07 | safety policy | Pass | Pass | 0.012 | 0.027 | +0.015 |

| LOG-01 | safety policy | Pass | Pass | 0.007 | 0.009 | +0.002 |

| SRCH-01 | browser | Pass | Pass | 25.443 | 28.339 | +2.896 (+11.4%) |

| SRCH-10 | browser | Pass | Pass | 6.611 | 10.503 | +3.892 (+58.9%) |

| FIL-01 | browser | Pass | Pass | 21.777 | 32.064 | +10.287 (+47.2%) |

| FIL-14 | browser | Pass | Pass | 14.912 | 22.494 | +7.582 (+50.8%) |

| FIL-15 | browser | Pass | Pass | 74.232 | 111.731 | +37.499 (+50.5%) |

Figure 5.2: per-test time in Run 1 and Run 2 (log scale, so a 6 s test and a 112 s test can be read together)

Figure 5.3: left, how the 62.2 s increase adds up; right, each test’s share of Run 1 time against its share of the increase

Figure 5.4: Run 2 time divided by Run 1 time for each browser test

Reading Figures 5.2 to 5.4: FIL-15 added 37.5 s, which is 60.3% of the 62.2 s JUnit increase (59.7% of the 62.8 s summary increase), so it is the largest single contributor. It is also the longest test, 51.8% of Run 1 time, so its share of the increase is only about 8 points above its share of the baseline. The more telling pattern is that four of five browser tests took 1.47 to 1.59 times as long while SRCH-01 took 1.11 times as long. A slowdown spread across most tests points to a run-wide condition (machine load, network, or site response time) rather than to something specific to filter pagination. The saved data cannot say which, because machine load and network round-trip time were not recorded.

API test results. The sample report outline asks for at least one API test. Rokomari’s book search is served as server-rendered HTML, and the only JSON endpoint found (searchautocomplete/v2) needs a browser-held application key, so the API suite was run at two levels: Postman GET requests against the public search page (API-BS-01 to 03) and pytest-Playwright tests that watch the browser (API-BS-04 to 06). The consolidated report is automation/reports/rokomari_api_test_suite.html, supported by docs/postman_book_search_api_test_report.md, evidence/book_search_api, evidence/api_bs_06_implementation and evidence/api_json_scenarios.

Table 5.4: API test suite results (6 designed scenarios)

| ID | Scenario | Tool and run time | Result | Evidence |

| --- | --- | --- | --- | --- |

| API-BS-01 | Valid keyword search | Postman, 6 Dec 05:58 UTC | Pass (HTML level) | 200, 527,681 characters, 128 unique /book/ links, Himu present |

| API-BS-02 | HTTP status | Postman, same request | Pass (HTML level) | HTTP 200 |

| API-BS-03 | Content type | Postman, same request | Pass (HTML level) | text/html; charset=utf-8 |

| API-BS-04 | JSON structure | pytest browser, 6 Dec 21:36 UTC (7 Dec 03:36 local) | Fail | Timeout waiting for the search box; no JSON captured |

| API-BS-05 | Returned JSON titles | not run | Blocked | Needs a captured payload from API-BS-04 |

| API-BS-06 | No-results behaviour | pytest browser, 6 Dec 21:14 UTC (7 Dec 03:14 local) | Pass (HTML/DOM level) | 200, text/html, 0 result cards; empty-state page in screenshot |

Figure 5.5: the six API scenarios, the tool that ran each, and the level at which each result holds

Counts: 6 designed, 5 executed (83.3%), 4 passed (80% of executed, 66.7% of designed), 1 failed, 1 blocked, 0 skipped. These agree with the consolidated report’s summary and with its scenario table. The report is dated, which is the local (UTC+06:00) date of the two pytest runs; in UTC all three runs fall on 6 December. For timing, API-BS-06 took 30.757 s in the JUnit file, 31.113 s for the pytest session, and 32.841 s in summary.json. No pass is at JSON level: the JSON endpoint was identified, but direct replay returned 401 “Invalid API Key”, and no key was copied into any file.

## 5.2 AI analysis and my verification

No AI diagnosis or original transcript was preserved for these runs. The claims below were prepared as later AI-assisted analysis for the Task 4 package and are therefore labelled as suggestions, not as established facts. The exact AI tool and session used to produce those claims are NOT PROVIDED in the available project records.

Method. Each claim was tested against saved evidence in the way published test-result-analysis guidance recommends: classify the outcome first, look for the same outcome in repeated executions, and separate a symptom from its cause. The reference points are ISO/IEC/IEEE 29119-3 (test completion report: deviations, blocked progress, measures, residual risk), the definition of a flaky test as one whose outcome changes without a change to the software version (Luo, Hariri, Eloussi and Marinov, FSE 2014), and the standard test-metric set of tests run, passed and failed, planned against executed, and coverage. References are listed at the end of 5.3.

Table 5.5: Manual Review Table, Task 4

| # | AI claim | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | A third-party survey-script HTTP 503 caused the no-results check to fail (AI-001) | Compared SRCH-10’s outcome and 503 flag in both runs (Figure 5.1) | Wrong | SRCH-10 passed in both runs: with the 503 in Run 1 and without it in Run 2, so the outcome did not follow the 503. No failure occurred to be explained. The 503 comes from survey.rokomari.io, a Rokomari domain, so “third-party” is also loose | Rejected for these runs; it says nothing about other days |

| 2 | FIL-15 is the largest contributor to the slower Run 2 (AI-002) | Subtracted JUnit times per test (Table 5.3); compared shares (Figure 5.3) | Partly correct | +37.5 s = 60.3% of the increase; but four of five browser tests took 1.47 to 1.59 times as long | Accepted as a contribution; cause left open |

| 3 | Run-time variation shows a one-off timing or network flake (AI-004) | Compared outcomes in both runs; applied the flaky-test definition (Figure 5.6) | Not verifiable | All 7 tests gave the same outcome twice. Times varied, but a time change is not an outcome change | Not a flake on this evidence; two runs cannot exclude one |

| 4 | API-BS-04 failed because the search endpoint was not observed and third-party 503s occurred (API suite report) | Read the trace of the failing run: timing of each call, every request, and the page snapshots (Figure 5.7) | Wrong | The test waited 30,000 ms for #desktop_search_field to be visible and timed out before typing anything, so no autocomplete call could have been made (0 of 247 requests). The same single survey-script 503 also occurred in the passing API-BS-06 run. The input exists in the page snapshots and the screenshot shows the page rendered | Reclassified as test issue TEST-ISSUE-01; why Playwright did not see the input as visible is open |

| 5 | API-BS-06 passed at HTML/DOM level (suite report) | Re-read the test assertions, summary.json, the trace HTML and the screenshot (Figures 5.8, 5.9) | Correct | Status 200, text/html, no error strings and 0 cards. The server HTML and the screenshot show “Sorry! No result found”, but the test does not assert that text | Kept; add an empty-state assertion |

| 6 | API-BS-01 to 03 passed at HTML level (suite report) | Read postman_execution.json | Correct | One request at 05:58 UTC: 200, text/html; charset=utf-8, Himu present, no error strings | Kept; repeat to show stability |

| 7 | The Postman negative request supports API-BS-06 (Postman report) | Compared the Postman response with the browser trace for the same URL (Figure 5.8) | Not verifiable | Postman saw 470,197 characters and 110 book links; the browser saw 135,631 characters, 5 links and the empty-state text. The cause of the difference (time, client or page variant) is not recorded | Rely on the browser observation; list the difference as unexplained |

| 8 | The valid keyword is “حیমু / হিমু” (suite report) | Compared code points with the test data | Wrong | The first form mixes Arabic-script letters (U+062D, U+06CC) with Bengali; the tests use হিমু (U+09B9 U+09BF U+09AE U+09C1) | Correct the report text |

Figure 5.6: how little two identical runs prove about flakiness (one-sided 95% bound, assuming independent runs)

With zero outcome changes in k repeats, the upper bound on the chance that a test flips is 1 − 0.05^(1/k). For two repeats of one test the bound is about 78%; for 14 test executions pooled it is about 19%; about 59 identical repeats are needed to bring it below 5%. The two runs are therefore consistent with a stable suite, but they cannot prove one. This is why AI-004 is marked not supported rather than disproved.

Figure 5.7: the failing API-BS-04 run, from its Playwright trace: time per step (left) and network outcome (right)

API-BS-04 is the only failed test among the runs this section examines, and the suite report explains it by a missing endpoint and 503s. The trace says otherwise. The run took 81.5 s: 21.2 s to load the home page, then a 30,000 ms wait for the search input that timed out, then a 19.5 s full-page screenshot. The test code types the query only after that wait, so the test never typed, and no searchautocomplete request exists in the trace. Of 247 requests, 208 returned 200, 34 got no response (the test fixture aborted them: 32 POST and 2 GET calls to analytics, advertising and chat hosts), and one was the survey-script 503. The page itself rendered: the screenshot shows the full home page and a search bar. The cause of the timeout is not determined by the saved evidence; the search input sits inside an animated placeholder component (react-typed), and a visibility check there is a plausible, untested suspect.

Figure 5.8: the same negative URL seen by Postman and by the browser trace, next to the valid search

The Postman report warns that a link count is not proof of empty or non-empty results, and Figure 5.8 shows why: the negative page in Postman has 110 book links against 128 for a valid search. But the browser trace of the same URL, taken about 15 hours later, has 5 links and the empty-state text in the server HTML. The two observations of one URL differ in size by 3.5 times. The saved data cannot say whether the site’s answer changed over time, differed by client, or varied between page variants. This is why API-BS-06 is accepted on the browser observation only, with the Postman negative request kept as an unexplained difference.

Figure 5.9: the API-BS-06 screenshot (top part): the empty-state page for the query qzxvNoSuchRokomariBook_84721

The consolidated report file api_json_report.html contains no test entries, so the failure of API-BS-04 rests on the execution JSON, the log and the trace, not on that report.

Table 5.6: What the passing result does and does not check

| Test | What the code asserts | What it does not check |

| --- | --- | --- |

| SRCH-01 | Query text appears in the page body and at least one result card is present | Whether the results are relevant to the title |

| SRCH-10 | Zero result cards, and no “Internal Server Error” or “Application Error” text | That an empty-state message is shown: a blank page would also pass |

| FIL-01, FIL-14, FIL-15 | URL, selected filter and card counts | That every card lists the chosen author |

| REG-07, LOG-01 | Safety flags remain False | Any real registration or login behaviour |

| API-BS-01 to 03 | Status 200, content type text/html, keyword and book links present | Any JSON contract; repeatability |

| API-BS-06 | Status 200, text/html, no error strings, 0 result cards | That the empty-state message is shown |

| API-BS-04, 05 | A 200 application/json autocomplete response seen within 10 s after typing; then titles | Not reached: the run stopped at the search-box wait |

This table is read from tests/test_bdd_architecture.py and the step definitions, not from the runs. It matters for the conclusion: a green result means these assertions held, and the assertions are narrower than the scenario titles suggest.

## 5.3 Test Summary Report

The report follows the section headings of the ISO/IEC/IEEE 29119-3 test completion report so the content can be compared with published examples.

Figure 5.10: results at a glance

Table 5.7: Test Summary Report

| 29119-3 heading | Content |

| --- | --- |

| Summary of testing performed | Seven BDD tests in two runs on 9 December 2026 and a six-scenario API suite (Postman and pytest runs on 6 and 7 December 2026) against https://www.rokomari.com, read-only. BDD tests: five browser tests (SRCH-01, SRCH-10, FIL-01, FIL-14, FIL-15) and two safety-policy checks (REG-07, LOG-01). Windows 11, Python 3.14.8, headless Chromium, pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1, Playwright 1.57.0 |

| Deviations from planned testing | Seven of the 46 source scenarios were run. Registration and login are blocked by the production-safety policy. The pasted specification asked for one current run; two were executed at the student’s direction |

| Test completion evaluation | Both runs: 7 passed, 0 failed, exit code 0, same outcome for every test. Result for the selected tests: PASS |

| Factors that blocked progress | No authorised test account or staging site, so account scenarios could not be run. The JSON search endpoint needs a browser-held application key that must not be copied, so JSON checks need a browser-captured payload. Raw 9 December run folders were not available to me, only their summaries |

| Test measures | API suite: 6 designed, 5 executed, 4 passed (80% of executed; all at HTML or DOM level), 1 failed, 1 blocked. BDD: pass rate 100% (7/7); browser pass rate 100% (5/5); outcome changes 0 of 7; run time 144.4 s then 207.3 s (+43.5%); scenarios touched 7 of 46 (15.2%), in a browser 5 of 46 (10.9%); 14 warnings per run |

| Residual risks | (1) 84.8% of scenarios were not run. (2) Two runs cannot show stability. (3) A slowdown of 47 to 59% in four tests is unexplained. (4) The no-results check accepts a blank page and uses one query. (5) Browser version and commit were not recorded. (6) No JSON contract was validated: API-BS-04 failed and API-BS-05 stayed blocked. (7) The Postman and browser responses for the same negative URL differ and the cause is unknown |

| Test deliverables | Per-run JUnit, HTML report, summary.json, per-test logs, screenshots and traces; this report; the Task 4 package (reports/task4, docs/task4) |

| Reusable test assets | Page objects, step definitions, features and the production-safety guard; the chart script for this section |

| Lessons learned | Record the browser version, commit hash and per-test network facts at run time; add a second no-result query and an explicit empty-state assertion; a green result is only as strong as its assertions |

Figure 5.11: coverage of the 46 source scenarios by area

Defects and issues. No product defect is conclusively raised by the seven-test BDD run: all selected BDD tests passed, and the API-BS-04 failure is traced to test-orchestration behavior, not a verified Rokomari.com server defect. TEST-ISSUE-01 (proposed severity Medium, test reliability): API-BS-04 timed out waiting for the search input before a JSON request was captured; status open; evidence is in the trace and execution JSON under evidence/api_json_scenarios.

Limitations. (1) Two runs ten minutes apart from one machine and one network show repeatability, not stability over days. (2) The raw 9 December folders were not readable, so per-test times, outcomes and 503 flags rely on the package summaries. (3) Browser version and commit hash were not recorded. (4) Why Run 2 was slower is not determined. (5) The API results come from single runs on 6 and 7 December, not repeated runs. (6) The package’s Appendix G and its chart contain made-up pass, fail, skip and error cases for teaching. They were left out of this report because they are not evidence.

Acceptance decision: PASS for the selected seven BDD tests; API suite PASS at HTML/DOM level only, with no JSON acceptance and no overall project acceptance. Both preserved BDD runs met their selected assertions, so the 7-of-7 result is recorded. This pass covers only 7 of the 46 source scenarios and does not demonstrate that Rokomari.com is free of defects.

Recommendations. (1) Add an explicit empty-state assertion to SRCH-10 and a second no-result query. (2) Record browser version, commit hash and a per-test network summary in every run. (3) Run the suite in random order at least 10 times on different days before claiming it is stable. (4) Investigate the 1.47 to 1.59 times slowdown with timestamps for network and machine load. (5) Extend to the remaining 39 scenarios where the safety policy allows. (6) Fix and rerun API-BS-04: log the input’s visibility and size at the timeout, try waiting for the element to be attached and typing through the keyboard, then persist the JSON payload so API-BS-05 can run. (7) Add an empty-state text assertion to API-BS-06. (8) Re-send the negative request from Postman and from the browser in the same minute and record both bodies to explain the 470,197 against 135,631 character difference. (9) Fix the keyword typo in the suite report and make the pytest HTML report contain its test entries.

References. ISO/IEC/IEEE 29119-3 test completion report, example at https://opencourse.inf.ed.ac.uk/sites/default/files/https/opencourse.inf.ed.ac.uk/st/2024/iso-29119-3-examples.pdf. Q. Luo, F. Hariri, L. Eloussi, D. Marinov, “An Empirical Analysis of Flaky Tests”, FSE 2014, https://huang.isis.vanderbilt.edu/cs8395/paper/flakytest.pdf. Test-metrics overview (informal source), https://intigration.github.io/quality-assurance-istqb/how-to-define-track-report-validate-use-metrics-in-software-testing/index.html

# 6 Task 5 — Threat Modeling

## 6.1 Data-flow diagram

Figure 6.1 shows the main processes (P), data stores (D), external entities (E), data flows (F) and the three trust boundaries (red dashed). Threats are most likely wherever a flow crosses a boundary.

Figure 6.1 Data-flow diagram of rokomari.com with trust boundaries TB1–TB3 (dashed arrow: order released to fulfilment).

### Table 6.1a DFD elements

| ID | Type | Name | Description | Zone |

| --- | --- | --- | --- | --- |

| E1 | External entity | Customer (web / mobile app) | Buyers who browse, order, pay and read e-books through the website or the Android/iOS app. | TB1 Internet (untrusted) |

| E2 | External entity | Seller / Publisher | Publishers and sellers who list books, set prices and stock, and view sales reports. | TB1 Internet (semi-trusted) |

| E3 | External entity | Admin / Support staff | Rokomari staff who manage orders, refunds, users, coupons and content. | TB1 Internet (privileged) |

| E4 | External entity | Payment gateways | Mobile wallets (bKash, Nagad, Rocket etc.), card gateway and bank channels. Cash on Delivery (COD) is handled by couriers. | TB3 Third party |

| E5 | External entity | Courier / delivery partner | Own riders and partner couriers who collect parcels, deliver them and collect COD cash. | TB3 Third party |

| E6 | External entity | SMS / email provider | Sends OTPs, order confirmations and delivery notifications. | TB3 Third party |

| P1 | Process | Authentication & account mgmt | Registration, login (password / OTP / social login), password reset, profile and address book. | Application tier |

| P2 | Process | Catalog, search & reviews | Book listing pages, search, filters, ratings and customer reviews. | Application tier |

| P3 | Process | Cart, checkout & order mgmt | Cart, coupon / gift card application, price and delivery-fee calculation, order creation and cancellation. | Application tier |

| P4 | Process | Payment processing | Starts the payment with the gateway, receives the callback / IPN, verifies it and marks the order paid. | Application tier |

| P5 | Process | Fulfilment & delivery tracking | Packing, dispatch to courier, status updates, returns and COD reconciliation. | Application tier |

| P6 | Process | E-book / audiobook delivery | Checks entitlement and serves protected digital content to the reader app. | Application tier |

| P7 | Process | Seller & admin portal | Back-office web portal for catalog, order, refund, user and coupon management. | Application tier |

| D1 | Data store | User DB | Names, phone numbers, emails, addresses, password hashes, OTP state. | TB2 Data tier |

| D2 | Data store | Catalog & review DB | Books, prices, stock, publisher data, reviews and ratings. | TB2 Data tier |

| D3 | Data store | Order & payment DB | Orders, payment status / transaction IDs, coupons, refunds, delivery status. | TB2 Data tier |

| D4 | Data store | Digital content store | Encrypted e-book and audiobook files and licence records. | TB2 Data tier |

| D5 | Data store | Audit / application logs | Admin actions, order status changes, errors and access logs. | TB2 Data tier |

### Table 6.1b Data flows

| ID | From → To | Data carried | Notes |

| --- | --- | --- | --- |

| F1 | E1 → P1 | Registration / login credentials, OTP, social-login token | HTTPS over the public Internet; crosses TB1. |

| F2 | P1 ↔ D1 | Profile, password hash, OTP state, addresses | Internal DB connection; crosses TB2. |

| F3 | P1 → E6 | OTP and notification messages (phone / email) | Provider API; crosses TB3. Each message has a cost. |

| F4 | E1 → P2 | Search terms, filters, review text and ratings | HTTPS; user-controlled input. |

| F5 | P2 ↔ D2 | Catalog reads, review writes | Internal DB connection; crosses TB2. |

| F6 | E1 → P3 | Cart, delivery address, coupon code, place-order request | HTTPS; price-related fields must not be trusted from the client. |

| F7 | P3 ↔ D3 | Order records | Internal DB connection; crosses TB2. |

| F8 | P3 → P4 | Payment request (order reference, amount, method) | Internal call. |

| F9 | P4 ↔ E4 | Payment initiation / redirect; callback (IPN) with status and transaction ID | HTTPS; callback arrives from the Internet; crosses TB3. |

| F10 | P4 → D3 | Verified payment status, transaction ID | Internal DB connection; crosses TB2. |

| F11 | P5 → E5 | Dispatch details: recipient name, phone, address, COD amount | Courier API / app; crosses TB3. |

| F12 | E5 → P5 | Delivery status, failed-delivery reason, COD collected | Courier API / app; crosses TB3. |

| F13 | P5 ↔ D3 | Order and delivery status updates | Internal DB connection; crosses TB2. |

| F14 | E1 → P6 | Request to open / stream a purchased e-book or audiobook | HTTPS from reader app; crosses TB1. |

| F15 | P6 ↔ D4 | Entitlement lookup, encrypted content, licence keys | Internal; crosses TB2. |

| F16 | E2 → P7 | Book listings, prices, stock, sales reports | HTTPS; crosses TB1. |

| F17 | E3 → P7 | Admin actions: orders, refunds, users, coupons | HTTPS; highest-privilege flow; crosses TB1. |

| F18 | P7 ↔ D2 | Catalog edits | Internal DB connection; crosses TB2. |

| F19 | P7 ↔ D3 | Order, refund and coupon changes | Internal DB connection; crosses TB2. |

| F20 | P7 ↔ D1 | User administration and support lookups | Internal DB connection; crosses TB2. |

| F21 | P7 → D5 | Audit log entries | Internal; crosses TB2. |

### Table 6.1c Trust boundaries

| ID | Boundary | What crosses it and why it matters |

| --- | --- | --- |

| TB1 | Internet ↔ application tier (CDN / WAF) | All customer, seller and admin traffic (F1, F4, F6, F14, F16, F17). Everything here is attacker-controlled input until validated. |

| TB2 | Application tier ↔ data tier | Database and storage access (F2, F5, F7, F10, F13, F15, F18–F21). A flaw in the application becomes a data breach here. |

| TB3 | Application tier ↔ third parties | Payment callbacks (F9), courier data (F11, F12) and SMS / email (F3). Rokomari does not control these parties, so their messages must be verified and the data shared must be minimal. |

## 6.2 Human-first threat list

The report contains 12 human-authored threats in the available threat-model record. The student-statement and threat-model document describe these as a pre-AI list. However, no dated original prompt or preserved chat record verifies the pre-AI timing. They are therefore documented as human-authored candidate threats, not proven historical pre-AI work unless the student supplies the original dated evidence.

| ID | Threat (what could go wrong) | DFD element / flow | How an attacker could do it | Why it matters |

| --- | --- | --- | --- | --- |

| H-01 | Account takeover through credential stuffing or OTP guessing | P1 / F1 | Attacker replays leaked email-password pairs from other breaches, or brute-forces a 4–6 digit OTP, until a login succeeds. | Customers reuse passwords. A taken-over account exposes addresses, order history and purchased e-books. |

| H-02 | Price, quantity or delivery-fee tampering at checkout | P3 / F6 | Attacker intercepts the checkout request and edits the price, discount, quantity or shipping fee before it reaches the server. | Books can be bought at wrong prices, causing direct financial loss and inventory problems. |

| H-03 | Forged payment confirmation (fake callback / IPN) | P4 / F9 | Attacker sends a made-up "payment successful" callback for their own order, or replays an old one, so an unpaid order is marked paid. | Goods are shipped without payment. This is a direct revenue-theft path. |

| H-04 | Fake and bulk Cash-on-Delivery orders | P3 / F6 | Bots or pranksters place many COD orders with false names or other people's phone numbers and refuse delivery. | Wasted packing, courier and return costs; real customers' stock is blocked. COD is popular in Bangladesh, so this is cheap to do. |

| H-05 | Seeing other customers' orders by changing an ID (IDOR) | P3 / F6, F7 | A logged-in user changes the order ID or address ID in a URL or API call and receives someone else's name, phone and address. | Personal data leak and a privacy / legal problem; also enables stalking and targeted scams. |

| H-06 | SQL injection and cross-site scripting in search and review fields | P2 / F4 | Attacker enters crafted text in the search box, review form or address field to read the database or run script in other users' browsers. | Could expose the whole database or steal sessions of customers and admins. |

| H-07 | Coupon and gift-card abuse | P3 / F6 | A single-use coupon is reused, applied many times in parallel requests, stacked with other offers, or guessed. | Margin loss during campaigns such as the Boi Mela sales. |

| H-08 | E-book and audiobook piracy | P6 / F14, F15 | A buyer extracts the protected file or content stream from the reader app and shares it freely. | Publishers lose income and may stop listing with the platform. |

| H-09 | Seller or admin account compromise | P7 / F16, F17 | Weak or reused passwords, no second factor, or a guessable admin login URL let an attacker sign in to the back office. | An attacker could change prices, refund orders to themselves or download user data. Highest privilege = highest damage. |

| H-10 | Customer personal-data breach from the database or backups | D1, D3 | Unencrypted backup, exposed database port, or leaked credentials give direct access to names, phones and addresses. | Large number of users affected; reputation and legal consequences. |

| H-11 | Denial of service during big sales or by bots | Edge / P2, P3 | Flood of requests during a book fair sale or a deliberate DDoS makes the site slow or unavailable; bots can also hoard limited-stock items in carts. | Lost sales at the busiest time of the year. |

| H-12 | Phishing and fake "Rokomari" sites, SMS and calls | E1 (outside our system) | Attacker copies the site or sends SMS / social-media messages such as "your order failed, pay here" to collect wallet PINs, OTPs or card data. | Customers lose money and blame the brand. Very common against Bangladeshi e-commerce and mobile-wallet users. |

## 6.3 AI STRIDE output and Manual Review Table

### A. AI STRIDE output

The preserved threat-model record states that the AI assistant, identified as Claude, received the DFD description (elements, flows, and trust boundaries) and produced STRIDE output. The original prompt and chat history should be checked against Appendix A before presenting this text as an exact historical transcript.

Prompt: "Act as an application-security analyst. Below is the data-flow diagram of an online bookstore (elements E1–E6, P1–P7, D1–D5, flows F1–F21, trust boundaries TB1–TB3). Apply STRIDE to each element and to every flow that crosses a trust boundary. For each threat give the element, the STRIDE category and a one-sentence description. Be specific to this system, not a generic OWASP list."

The AI returned 21 threats, shown in Table 6.3a without changes to their meaning.

### Table 6.3a AI-generated STRIDE threats

| AI ID | DFD element | STRIDE | AI-identified threat |

| --- | --- | --- | --- |

| A-01 | P1 Authentication | Spoofing | Credential stuffing and brute force on login and OTP verification allow impersonation of a customer. |

| A-02 | P1 Authentication | Spoofing | Session tokens or mobile-app access tokens can be stolen, fixated or replayed because of long lifetimes or missing cookie flags. |

| A-03 | P1 Authentication | Information disclosure | Login, registration and password-reset responses reveal whether a phone number or email is registered (account enumeration). |

| A-04 | P3 Cart & order | Tampering | Price, quantity, discount or shipping fee in the checkout request can be altered by the client. |

| A-05 | P3 Cart & order | Information disclosure | Order and address endpoints accept object IDs without checking ownership (IDOR). |

| A-06 | P3 / P7 Orders | Repudiation | Order cancellations, status changes and refunds are not logged with who / when / what, so users or staff can deny actions. |

| A-07 | P4 Payment | Spoofing | A forged or replayed gateway callback marks an order as paid without a real payment. |

| A-08 | P4 Payment | Information disclosure | Card numbers or CVV are stored or logged in plaintext by the payment process. |

| A-09 | P2 Search & reviews | Tampering | SQL injection and stored XSS through search, review and address inputs. |

| A-10 | D1 User DB | Information disclosure | Database dump or an exposed backup reveals user personal data and password hashes. |

| A-11 | D3 Order DB | Tampering | An insider or a compromised admin account edits order, payment or refund records directly. |

| A-12 | P6 E-book delivery | Information disclosure | DRM or content encryption is bypassed and the file is extracted from the reader app. |

| A-13 | P7 Admin portal | Elevation of privilege | A seller account calls admin functions or edits a role parameter to gain admin rights (broken access control). |

| A-14 | P7 Admin portal | Spoofing | Admin accounts without multi-factor authentication can be taken over by phishing or password reuse. |

| A-15 | Edge / P2, P3 | Denial of service | Volumetric DDoS or bot traffic exhausts capacity; bots hoard limited stock in carts. |

| A-16 | P2 Reviews | Tampering | Fake or paid reviews and ratings are posted by bots or competitors to manipulate rankings. |

| A-17 | F3 / E6 SMS | Denial of service | Attacker repeatedly triggers OTP SMS to many numbers (SMS pumping), creating large provider bills and blocking real OTPs. |

| A-18 | F11 / E5 Courier | Information disclosure | Delivery app or API shows riders more customer data (phone, full address, order history) than needed, and for longer than needed. |

| A-19 | E1 Mobile app | Information disclosure | API keys or secrets hard-coded in the app; no certificate pinning, so traffic can be intercepted on a rooted device. |

| A-20 | P3 Checkout page | Tampering | A compromised third-party script (analytics, chat, ads) injects a card / wallet-data skimmer into the checkout page. |

| A-21 | D1–D5 hosting | Tampering | Physical theft of servers from the data centre leads to data compromise. |

### B. Manual review table

I checked every AI threat against the DFD, my assumptions and my own list. Dispositions: Accepted (new threat I had missed), Modified (valid but changed or merged), Duplicate (already in my list), Rejected (not applicable or out of scope).

### Table 6.3b Manual review of AI output

| AI ID | Disposition | Maps to | My reasoning | Final ID |

| --- | --- | --- | --- | --- |

| A-01 | Duplicate | H-01 | Same as my H-01. AI adds nothing new. | T-02 |

| A-02 | Accepted (new) | — | I missed session handling. Valid because the mobile app and web both keep users logged in for long periods. Will check cookie flags, rotation on login and server-side logout. | T-12 |

| A-03 | Accepted (new) | — | Valid and easy to test. Phone-number login is the norm here, so enumeration is realistic and helps targeted phishing. Rated low impact on its own. | T-18 |

| A-04 | Duplicate | H-02 | Same as H-02. | T-08 |

| A-05 | Duplicate | H-05 | Same as H-05. | T-09 |

| A-06 | Modified | A-11 | Real, but AI states it as a customer-denial problem. The bigger risk is that staff actions are not traceable. I merged it with A-11 into one threat about insider tampering and weak audit trail. | T-19 |

| A-07 | Duplicate | H-03 | Same as H-03. AI did not mention checking the amount and transaction ID, so I added that to the mitigation. | T-14 |

| A-08 | Rejected | — | Rokomari redirects customers to the gateway's hosted payment page (assumed from the checkout flow), so card data should not reach P4. Out of scope for the application, but I added a test to confirm that no card data appears in requests or logs. | — |

| A-09 | Duplicate | H-06 | Same as H-06. AI correctly adds stored XSS in reviews. | T-05 |

| A-10 | Duplicate | H-10 | Same as H-10. | T-07 |

| A-11 | Modified | A-06 | Valid insider-threat scenario. Merged with A-06 (see above). | T-19 |

| A-12 | Duplicate | H-08 | Same as H-08. | T-11 |

| A-13 | Accepted (new) | — | My H-09 covers stolen credentials only. This is a different path: a legitimate seller account reaching admin features. Separate threat. | T-15 |

| A-14 | Duplicate | H-09 | Same as H-09; MFA is used as a mitigation there. | T-06 |

| A-15 | Duplicate | H-11 | Same as H-11. The point about cart hoarding by bots is useful, so I added it to T-03. | T-03 |

| A-16 | Accepted (new) | — | I missed this. Reviews drive book sales and publishers have a motive to inflate them. Low impact per incident. | T-20 |

| A-17 | Accepted (new) | — | Good catch: OTP SMS has a real cost per message, so abuse costs money as well as availability. Not in my list. | T-13 |

| A-18 | Accepted (new) | — | Valid. Riders receive customer phone and address by design; the risk is over-exposure and misuse (e.g. harassment). Rated medium. | T-17 |

| A-19 | Accepted (new) | — | Valid but needs a rooted device or a reverse-engineered APK, so likelihood and impact are both modest. | T-21 |

| A-20 | Accepted (new) | — | I had not considered third-party scripts. Low likelihood but severe if it happens on the checkout page. | T-16 |

| A-21 | Rejected | — | Physical security belongs to the hosting provider and is outside this application-level model. Generic threat, not specific to the DFD. | — |

### Review summary

21 AI threats: 9 duplicates of my list, 2 rejected, 2 modified and merged into one, and 8 accepted as new. Together with my 12 threats this gives 21 final threats.

The AI found what I missed: session handling (T-12), account enumeration (T-18), seller-to-admin escalation (T-15), fake reviews (T-20), SMS pumping (T-13), courier data over-exposure (T-17), third-party scripts on checkout (T-16), mobile-app secrets (T-21) and the audit trail (T-19).

I found what the AI missed: fake bulk COD orders (H-04), coupon abuse (H-07) and phishing / brand spoofing (H-12). These are business-logic and local-context threats that do not appear in a DFD.

Two AI threats (A-08 card data in plaintext, A-21 physical server theft) were rejected because they depend on assumptions that do not fit this system or lie outside the application scope.

Manual Review Table (course format): summary of the item-by-item review above.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | A-02, 03, 13, 16–20: new threats | Compared with DFD and own list | Correct | Table 6.3b | Accepted as T-12, 13, 15–18, 20, 21 |

| 2 | A-06 and A-11: audit and insider tampering | Compared with DFD | Partly correct | Table 6.3b | Merged into T-19 |

| 3 | A-08: card data stored in plaintext | Checked payment-flow assumption (hosted gateway page, assumed) | Wrong | DFD assumptions | Rejected; test added |

| 4 | A-21: physical server theft | Checked scope | Wrong | Hosting is out of scope | Rejected |

| 5 | Fake COD orders, coupon abuse, phishing | Own list compared with AI list | Missed by AI | H-04, H-07, H-12 | Kept in final table |

## 6.4 Final rated threat table

Each threat is rated with Risk = Likelihood x Impact, using a 1–5 scale. The ratings are the student’s judgement for a typical Bangladeshi e-commerce service and should be rechecked with real incident, architecture, traffic, and abuse data.

### Rating scales

| Level | Likelihood | Impact |

| --- | --- | --- |

| 1 | Rare: needs unusual skill or access | Negligible: no real harm |

| 2 | Unlikely: possible but hard | Minor: limited harm to a few users or small cost |

| 3 | Possible: could happen in a year | Moderate: personal data or money of some users; noticeable cost |

| 4 | Likely: tools and know-how are common | Major: many users or large financial loss; publisher / partner trust damaged |

| 5 | Almost certain: happens regularly to similar sites | Severe: mass data breach, long outage or heavy financial and legal damage |

| Risk band | Score (L × I) | Expected response |

| --- | --- | --- |

| Critical | 20–25 | Fix or add strong mitigation immediately; track weekly. |

| High | 12–19 | Fix in the next release cycle; verify with a test case. |

| Medium | 6–11 | Plan and schedule; accept temporarily with monitoring. |

| Low | 1–5 | Accept or fix when convenient. |

### Table 6.4 Final rated threats (sorted by risk)

| ID | Threat | Source | STRIDE | L | I | Risk | Rating | Main mitigation |

| --- | --- | --- | --- | --- | --- | --- | --- | --- |

| T-01 | Phishing and fake Rokomari sites / SMS / calls used to steal OTPs, PINs and payments | H-12 | Spoofing | 5 | 4 | 20 | Critical | Publish SPF, DKIM and DMARC (reject); monitor look-alike domains and take them down; use a fixed SMS sender ID; never ask for OTP or PIN in calls or links; in-app and website warning banners; customer awareness messages. |

| T-02 | Account takeover by credential stuffing or OTP brute force | H-01, A-01 | Spoofing | 4 | 4 | 16 | High | Rate-limit and lock out per account, IP and device; CAPTCHA after failures; OTP of 6 digits, expiry of 3–5 minutes, limited attempts, single use; breached-password check; optional 2-step verification. |

| T-03 | DDoS and bot flooding / cart hoarding during sales | H-11, A-15 | Denial of service | 4 | 4 | 16 | High | CDN and WAF with rate limiting and bot management; autoscaling or a queue for flash sales; cart reservation timeout; cache catalog pages; DDoS protection from the hosting provider. |

| T-04 | Fake and bulk COD orders | H-04 | Tampering | 5 | 3 | 15 | High | Phone OTP confirmation before COD orders; limit open COD orders per phone and address; velocity checks and fraud score; block repeat refusers; advance payment for high-risk or high-value orders. |

| T-05 | SQL injection and XSS in search, reviews and address fields | H-06, A-09 | Tampering | 3 | 5 | 15 | High | Parameterised queries / ORM; output encoding; input validation; Content-Security-Policy; WAF rules; regular DAST scans and code review. |

| T-06 | Seller or admin account compromise | H-09, A-14 | Spoofing | 3 | 5 | 15 | High | Mandatory MFA for admin and seller accounts; IP allow-list or VPN for the admin portal; strong password policy; lockout and alerts on new-device login; least-privilege roles. |

| T-07 | Customer personal-data breach (database, backups, API over-sharing) | H-10, A-10 | Info. disclosure | 3 | 5 | 15 | High | Encryption in transit (TLS) and at rest; private network for databases; access-controlled, encrypted backups; field-level minimisation in API responses; DB activity monitoring; incident-response plan. |

| T-08 | Price, quantity, discount or delivery-fee tampering | H-02, A-04 | Tampering | 3 | 4 | 12 | High | Server-side price and total calculation only; ignore client-sent amounts; reject negative or fractional quantities; integrity checks between cart and order. |

| T-09 | IDOR on orders and addresses | H-05, A-05 | Info. disclosure | 3 | 4 | 12 | High | Check object ownership on every request; use non-guessable IDs; automated access-control tests in CI; return 404 for foreign objects. |

| T-10 | Coupon and gift-card abuse (reuse, race condition, stacking) | H-07 | Tampering | 4 | 3 | 12 | High | Atomic, single-use redemption with DB constraint; per-user limits and stacking rules; long random codes; alerts on unusual redemption rate. |

| T-11 | E-book / audiobook piracy | H-08, A-12 | Info. disclosure | 4 | 3 | 12 | High | Encrypted content with per-user licence keys; short-lived signed URLs; device limits; visible and invisible watermarking; detect mass downloads; legal take-down process. |

| T-12 | Session or token hijacking | A-02 | Spoofing | 3 | 4 | 12 | High | Secure, HttpOnly, SameSite cookies; rotate session ID on login; short token lifetime with refresh; server-side logout and revocation; secure token storage in the app. |

| T-13 | OTP SMS pumping / flooding | A-17 | Denial of service | 4 | 3 | 12 | High | Cooldown between OTP requests; per-number, per-IP and per-device limits; CAPTCHA before sending SMS; country / prefix filtering; spend alerts with the SMS provider. |

| T-14 | Forged or replayed payment callback | H-03, A-07 | Spoofing | 2 | 5 | 10 | Medium | Verify the gateway signature; confirm status with a server-to-server validation call; match amount, currency and order ID; ignore duplicate transaction IDs; allow-list gateway IPs where offered. |

| T-15 | Seller-to-admin privilege escalation | A-13 | Elevation of privilege | 2 | 5 | 10 | Medium | Server-side role checks on every admin endpoint; separate admin and seller applications or paths; never trust role fields from the client; periodic permission review. |

| T-16 | Malicious third-party script on checkout page | A-20 | Tampering | 2 | 5 | 10 | Medium | Strict CSP with an allow-list; Subresource Integrity for external scripts; remove unnecessary third-party scripts from checkout; script change monitoring. |

| T-17 | Courier app / API over-exposes customer data | A-18 | Info. disclosure | 3 | 3 | 9 | Medium | Show only data for assigned orders; mask phone numbers or use call-masking; expire access after delivery; log rider data access; contractual data-protection terms. |

| T-18 | Account enumeration through login / reset / registration | A-03 | Info. disclosure | 4 | 2 | 8 | Medium | Identical responses and similar timing for existing and non-existing accounts; rate limiting; CAPTCHA on reset and registration. |

| T-19 | Insider tampering with orders / refunds and weak audit trail | A-06, A-11 | Repudiation | 2 | 4 | 8 | Medium | Append-only audit log of all admin and status changes (who, when, old / new value); approval for refunds above a limit; separation of duties; alerts on unusual refunds. |

| T-20 | Fake or paid reviews and ratings | A-16 | Tampering | 4 | 2 | 8 | Medium | Verified-purchase badge or purchase-only reviews; rate limits and CAPTCHA; spam / duplicate detection; report and moderation workflow. |

| T-21 | Secrets and insecure traffic in the mobile app | A-19 | Info. disclosure | 3 | 2 | 6 | Medium | No secrets in the app; certificate pinning; root / jailbreak awareness; obfuscation; keep API keys server-side. |

### Figure 6.4 Risk heat map (threat IDs placed by likelihood and impact)

| Likelihood ↓ Impact → | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Severe |

| --- | --- | --- | --- | --- | --- |

| 5 Almost certain |  |  | T-04 | T-01 |  |

| 4 Likely |  | T-18, T-20 | T-10, T-11, T-13 | T-02, T-03 |  |

| 3 Possible |  | T-21 | T-17 | T-08, T-09, T-12 | T-05, T-06, T-07 |

| 2 Unlikely |  |  |  | T-19 | T-14, T-15, T-16 |

| 1 Rare |  |  |  |  |  |

### Result

21 threats rated: 1 Critical, 12 High, 8 Medium, 0 Low.

The only Critical item is phishing and brand spoofing (T-01). It happens outside the application, so technical fixes (DMARC, domain monitoring, fixed SMS sender ID) must be combined with customer awareness.

The next priorities are account takeover (T-02), DDoS during sales (T-03), fake COD orders (T-04), injection flaws (T-05), admin compromise (T-06) and personal-data breach (T-07).

Threats on the payment path (T-14) and in the admin portal (T-15) have low likelihood but severe impact, so they stay on the list and are verified by test cases even though their score is Medium.

## 6.5 Security test cases

One test case is defined for each final threat in Table 6.4. They are procedure-level cases that can be repeated by another tester. All tests require approved accounts and written authorization; heavy-load and payment tests belong in a staging environment or gateway sandbox. The Result column remains open because the tests were not executed.

| Test ID | Threat | Objective | Steps | Expected (secure) result | Tool / method | Result |

| --- | --- | --- | --- | --- | --- | --- |

| TC-01 | T-01 | Check the domain's defences against spoofed email and look-alike sites. | 1. Query the SPF, DKIM and DMARC DNS records of the domain. 2. Generate look-alike domains and check which are registered. 3. Check that payment links in official SMS / email only point to the official domain. | DMARC policy is quarantine or reject; look-alike domains are monitored; official messages never contain third-party payment links. | dig, MXToolbox, dnstwist |  |

| TC-02 | T-02 | Confirm login and OTP attempts are limited. | 1. With my own test account, submit repeated wrong passwords (slowly, within authorised limits). 2. Request an OTP and submit repeated wrong codes. 3. Re-use an OTP after success and after expiry. | Lockout or CAPTCHA appears after a small number of failures; OTP expires in minutes, is single-use and blocked after limited attempts; error text is generic. | Burp Suite (Intruder), manual |  |

| TC-03 | T-03 | Check rate limiting and behaviour under heavy load. | 1. On a staging copy (or with written permission), send a controlled burst of search and add-to-cart requests. 2. Observe response codes, WAF / CDN headers and latency. 3. Add the same limited-stock item to many carts from one client. | Excess requests are throttled (HTTP 429 / challenge); the site stays responsive; cart reservation expires; stock cannot be hoarded indefinitely. | k6, JMeter, browser dev tools |  |

| TC-04 | T-04 | Verify controls against fake and bulk COD orders. | 1. Place several COD orders in a short time with the same test phone and address. 2. Place a COD order with an unverified phone number. 3. Check whether a very high-value COD order is allowed. | Phone verification is required; a per-phone limit or review step blocks repeated orders; high-risk orders are routed to advance payment or manual check. | Manual, Burp Suite |  |

| TC-05 | T-05 | Make sure user input cannot change queries or run script. | 1. Enter standard injection test strings in the search box, review form and address fields. 2. Check responses for database errors or changed results. 3. Submit a harmless script-probe string in a review and view it as another test user. | Input is treated as text; no database error or behavioural change; script probes are encoded and not executed; CSP header present. | OWASP ZAP, sqlmap (staging only), manual |  |

| TC-06 | T-06 | Check protection of the admin and seller portals. | 1. Confirm the portal is not reachable from unauthorised networks or guessable paths. 2. Check that MFA is enforced at login for a test admin / seller account. 3. Test lockout after repeated failed logins. | Admin portal is restricted; MFA is mandatory; repeated failures trigger lockout and alert. | Manual, Burp Suite, Nmap |  |

| TC-07 | T-07 | Check encryption and data minimisation. | 1. Scan TLS configuration and HSTS on the public hosts. 2. Review API responses for fields the page does not need (full phone, other users' data). 3. Verify (by configuration review) that databases are not publicly reachable and backups are encrypted. | Only strong TLS versions and ciphers; HSTS enabled; responses contain only needed fields; no public database ports; encrypted backups. | testssl.sh, Nmap, Burp Suite, config review |  |

| TC-08 | T-08 | Confirm the server ignores client-sent prices. | 1. Intercept the place-order request with my test account. 2. Change unit price, discount, shipping fee, and set a negative or zero quantity. 3. Forward the request and check the order total. | Server recalculates the total or rejects the request; order total always matches the catalog price. | Burp Suite (Repeater) |  |

| TC-09 | T-09 | Check that users cannot access each other's data. | 1. Create two test accounts, A and B, each with an order and an address. 2. Replay A's order, address and invoice requests using B's session. 3. Try neighbouring IDs. | Every foreign object returns 403 or 404; no personal data of A is shown to B. | Burp Suite (Autorize), manual |  |

| TC-10 | T-10 | Test that single-use coupons are really single-use. | 1. Redeem a test coupon, then try to redeem it again. 2. Send two redemption requests at the same moment. 3. Try stacking with another offer and using an expired code. | Only one redemption succeeds; stacking and expired codes are refused with clear messages. | Burp Suite (parallel requests) |  |

| TC-11 | T-11 | Check protection of purchased digital content. | 1. Open a purchased e-book in the reader app and attempt to locate the file or stream on the device and in traffic. 2. Reuse a content URL after it should have expired. 3. Try to open the same licence on more devices than allowed. | Content is encrypted on the device and in transit; URLs are short-lived; device limit is enforced. | Burp Suite, MobSF, manual |  |

| TC-12 | T-12 | Check session and token handling. | 1. Inspect cookie attributes (Secure, HttpOnly, SameSite). 2. Compare the session ID before and after login. 3. Log out, then replay the old token. | Flags are set; session ID changes on login; old token is rejected after logout. | Browser dev tools, Burp Suite |  |

| TC-13 | T-13 | Verify limits on OTP / SMS requests. | 1. Request an OTP repeatedly for one of my own numbers. 2. Request OTPs for several different test numbers from the same device. 3. Check whether a CAPTCHA or cooldown appears. | Cooldown and caps per number, IP and device; CAPTCHA or block before many messages are sent. | Burp Suite, manual |  |

| TC-14 | T-14 | Confirm unsigned or altered callbacks are rejected. | 1. In the gateway sandbox, create a pending test order. 2. Send a callback with no signature, a wrong signature, a different amount and a replayed transaction ID. 3. Check the order status after each. | All forged callbacks are rejected; order stays unpaid; only a server-verified payment marks it paid. | Gateway sandbox, Postman |  |

| TC-15 | T-15 | Verify role-based access control on admin functions. | 1. Log in as a test seller. 2. Call admin URLs and APIs directly and try changing a role or user-type parameter. 3. Repeat as a normal customer. | All attempts return 403; no role change takes effect. | Burp Suite (Autorize), Postman |  |

| TC-16 | T-16 | Review third-party script exposure on checkout. | 1. List every external script loaded on the cart and checkout pages. 2. Check the Content-Security-Policy and Subresource Integrity attributes. 3. Check how script changes are monitored. | Only necessary, allow-listed scripts; CSP and SRI present; change monitoring in place. | Browser dev tools, CSP Evaluator |  |

| TC-17 | T-17 | Check what the courier interface exposes. | 1. Using a test rider account, open an order that is not assigned to that rider. 2. Check whether customer details remain visible after delivery. 3. Check whether phone numbers are masked. | Unassigned orders are denied; data disappears or is masked after delivery. | Manual, Burp Suite |  |

| TC-18 | T-18 | Check that responses do not reveal registered accounts. | 1. Try login, registration and password reset with a registered and an unregistered test number / email. 2. Compare message text, status codes and response time. | Messages and status codes are identical; timing difference is not noticeable; rate limiting applies. | Burp Suite (Comparer), manual |  |

| TC-19 | T-19 | Verify that important changes are logged. | 1. With a test admin account, change an order status, apply a refund and edit a price. 2. Ask for the audit log entries. 3. Try to edit or delete a log entry. | Each action has who, when, old and new value; logs cannot be edited by the same user; refunds above the limit need approval. | Manual, log review |  |

| TC-20 | T-20 | Check controls against fake reviews. | 1. Post a review with a test account that has not bought the book. 2. Post several reviews quickly from one account. 3. Post duplicate review text. | Review needs a verified purchase or is flagged; rate limit and duplicate detection work. | Manual, Burp Suite |  |

| TC-21 | T-21 | Check the Android app for secrets and traffic protection. | 1. Run a static analysis on my own copy of the APK and search for hard-coded keys and tokens. 2. Route app traffic through an intercepting proxy on a test device. 3. Check whether the app still works after installing the proxy certificate. | No secrets found; certificate pinning blocks interception; sensitive data is not stored in plain text. | MobSF, apktool, Burp Suite |  |

Execution status: these threat test cases are designed but were not executed. The live service was not approved for account mutation, heavy load, or active security testing, and no staging environment or payment sandbox was available.

# 7 Task 6 — Security Report Analysis

Status: ZAP scan artifacts are available. The session name and alert-source details indicate passive scanning of public pages; no active-scan execution is established by these artifacts. The HTML report was generated on 11 December 2026 at 05:22:55 UTC, and the JSON on 11 December 2026 at 05:32:46 UTC, using ZAP 2.17.0. These records establish scanner observations, not authorization or confirmed vulnerabilities.

## 7.1 Scan type and target (local or passive)

Target and scan type: the saved session is named rokomari_passive, and the High Vulnerable JS Library alert is explicitly marked as a Passive source. The UI screenshot shows the public target https://www.rokomari.com and context exclusions visibly including login, register, signup, cart, and checkout paths. The HTML report lists 34 recorded origins, including www.rokomari.com, Rokomari-related subdomains, and external services. The available evidence supports passive observation of public browsing traffic; it does not show an active scan. No written authorization record or exact command/configuration export was found, so authorization and complete scope cannot be asserted.

Figure 7.1: ZAP session rokomari_passive showing the public target and visible context exclusions for account and checkout paths. This documents configuration only, not written authorization.

## 7.2 ZAP report summary

The HTML report and ZAP UI summary show 53 alert entries across 34 recorded origins: 1 High, 9 Medium, 11 Low, and 32 Informational. The Markdown summary lists only 1 High and 9 Medium, with Low and Informational shown as zero, so it is inconsistent with the HTML/UI summary. The JSON is scoped to https://www.rokomari.com:443 and contains 6 distinct alert types, all riskcode 2 (Medium), across 18 instances; it does not represent the broader multi-origin HTML report. These counts describe scanner alerts, not confirmed vulnerabilities. Table 7.1 reconciles the artifact scopes.

| Artifact | Scope | Reported counts | Interpretation |

| --- | --- | --- | --- |

| HTML report and ZAP UI screenshot | 34 recorded origins; aggregate multi-origin report | 1 High, 9 Medium, 11 Low, 32 Informational (53 total) | Includes Rokomari-related and external origins. |

| Markdown report | Aggregate summary; scope details not tabulated | 1 High, 9 Medium, 0 Low, 0 Informational | Inconsistent with HTML/UI for Low and Informational counts. |

| JSON report | https://www.rokomari.com:443 only | 6 distinct alert types, all Medium; 18 instances | Host-specific, not comparable to the multi-origin aggregate; no High alert in this JSON scope. |

Table 7.1: Reconciliation of ZAP HTML, Markdown, and host-scoped JSON evidence.

Figure 7.2: ZAP HTML/UI aggregate alert counts across 34 recorded origins. Alert counts are tool output, not confirmed vulnerabilities.

Figure 7.3: ZAP marks the DOMPurify 3.4.11 asset on chat.rokomari.io as a High Vulnerable JS Library alert (Passive source; Medium confidence). CVE references and applicability require owner verification.

## 7.3 AI triage and my verification of 3 findings

The table below provides AI-assisted triage of three actual alerts and documentary verification against the saved HTML, JSON, and screenshots. This is artifact-level verification only: no exploit attempt or active retest is claimed. The student reports reviewing and confirming the verdict classifications; this does not establish exploitability, validate impact, or substitute for site-owner validation.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | Vulnerable JS Library: DOMPurify 3.4.11 (ZAP High) | HTML Alert Detail and UI screenshot identify an asset under chat.rokomari.io, the version string, two CVE references, Passive source, and Medium confidence. | Partly correct | HTML Alert Detail; Screenshot 2026-12-11 051831.png. The www.rokomari.com JSON is a different origin scope. The scanner fingerprint is present; version currency, component ownership, advisory applicability, and exploitability are not independently verified. | Ask the chat service owner to confirm the deployed package/version against its dependency inventory and advisories; update if affected, then rerun an authorized passive check. |

| 2 | Content Security Policy: missing form-action fallback, wildcard sources, and unsafe-inline directives (ZAP Medium) | The www.rokomari.com JSON records four CSP alert types on the homepage, /book, and /search, including the observed Content-Security-Policy header and affected directives. | Partly correct | JSON alert IDs 10055-13, 10055-4, 10055-5, and 10055-6; three public-page instances per alert type. These support reported header-hardening issues, but no injection path or exploitable impact was tested. | Have the site owner review the deployed CSP, define form-action, and narrow sources/inline allowances where compatible; validate with a controlled policy review. |

| 3 | Cross-Domain Misconfiguration (ZAP Medium) | The www.rokomari.com JSON records one GET response for a Cloudflare challenge-platform script path with access-control-allow-origin: *. | Partly correct | JSON alert ID 10098; one instance at /cdn-cgi/challenge-platform/scripts/jsd/main.js. Wildcard CORS is present on the recorded script response; exposure of authenticated or sensitive data is not demonstrated. | Confirm ownership and intended CORS behavior with the service owner; ensure no sensitive response is exposed cross-origin and restrict origins if unnecessary. |

Verification limit: these checks compare ZAP report contents and screenshots only. They are not active retests or penetration tests. Student confirmation applies to the verdict classifications only and is not maintainer or site-owner sign-off.

## 7.4 Security summary

The artifacts support passive ZAP observations of public-page responses and identify configuration/library leads for follow-up. The High alert is on chat.rokomari.io, not the www.rokomari.com JSON scope. CSP and CORS observations are evidenced in the main-host JSON, but the scan alone does not establish exploitability, exposure of protected data, or a confirmed product vulnerability. No active security testing was performed for this report revision. A site owner should validate the flagged library, response headers, ownership boundaries, and remediation before making a security conclusion.

# 8 Task 7 — Load Test Profiling

This is a theoretical workload model. It was not executed at the modeled scale, and no live Rokomari load test is claimed. Third-party figures and links are reproduced as recorded in the Task 7 document and remain third-party estimates until the student verifies each source and extracts the relevant date and metric.

Rokomari.com does not publish traffic, capacity or infrastructure data. This profile therefore combines (a) public facts about the platform and its campaigns, (b) third-party analytics estimates, (c) general e-commerce benchmarks and (d) transparent engineering estimates. No internal figure is claimed. Every value below carries one of these labels:

| Label | Meaning |

| --- | --- |

| V | Verified: stated in a public source about Rokomari (press, Wikipedia, app-store listing). |

| 3P | Third-party analytics estimate (Semrush, Similarweb, StatCounter). Indicative only; not confirmed by Rokomari. |

| B | General industry benchmark (not specific to Rokomari). |

| E | Engineering estimate or assumption made for this model. |

| D | Derived by calculation from other values shown in this document. |

Verified functionality and user journey (basis for the activity list)

| Observation | Detail | Label / source |

| --- | --- | --- |

| Business | Online bookstore launched 19 by Onnorokom group; Bangla and English; also sells other products (Online Trade Fair,, 600+ brands). | V [1][7] |

| Catalogue size | More than 200,000 titles on website and app. | V [1][3] |

| Channels | Website, iOS and Android apps; e-books readable in app and web; 'Look Inside' preview. | V [8][9] |

| Journey | Browse, search, book page with ratings/reviews, add to cart, login prompt when continuing, delivery address, payment, order tracking. | V [2][8][14] |

| Payment | Cash on delivery, mobile banking and cards (payment-selection screen in app listing). | V [8][9] |

| Seasonality | Orders typically 1,000-2,000 books/day rising to 5,000-6,000/day in February (Ekushey Boi Mela); online fairs and cashback campaigns run in Feb-Mar. | V [2][6] |

| Not available | Internal RPS, concurrency, hosting, CDN, database or technology stack. The homepage could not be fetched automatically (bot protection), so journey steps rely on the sources above. | Not public |

## 8.1 Workload model with justification

### 8.1.1 Derivation Method and Formulas

The model is an open (arrival-rate) workload: new sessions arrive at a rate λ regardless of server speed, matching real customers. Concurrency follows Little's Law.

| Quantity | Formula | Meaning |

| --- | --- | --- |

| Daily sessions | S_day = V_month / 30 | Average sessions per day from monthly visits. |

| Session arrival rate | λ = S_hour / 3,600 | New sessions per second in the modelled hour. |

| Concurrent users | N = λ x T (Little's Law) | T = session duration in seconds. |

| Transactions per second | TPS = λ x P | P = user actions (page views plus key AJAX actions) per session. |

| HTTP requests per second | RPS = TPS x R = N x P x R / T | R = origin HTTP requests per action. |

| Orders | Orders = S x conversion | Conversion = ATC rate x checkout-start rate x completion rate. |

Core parameters (each justified; full assumption register in 8.2)

| Parameter | Value | Justification |

| --- | --- | --- |

| Baseline web visits | ~59,000/day | 1.77M visits in May 2025 / 30 = 59,000 (3P Semrush; Jul- range 1.74M-1.86M). Rounded to 60,000. [3P, D] |

| App/API uplift | +25% | Mobile app traffic (iOS/Android) is not in web-visit estimates; a 25% margin gives 60,000 x 1.25 = 75,000 sessions/day. [E] |

| Pages (actions) per session P | 5.0 | Similarweb: ~4.77 pages per visit (3P); rounded up to include add-to-cart AJAX actions. Above the 3.27 e-commerce average (B) because the catalogue is browse-heavy. [3P, B] |

| Think time Z (mean) | 45 s | Weighted mean of per-activity think times = 44.7 s (table 8.1.2). Consistent with ~49 s per page implied by Similarweb (234 s / 4.77). [3P, D] |

| Server response R_t (user-perceived) | 3 s budget | Upper bound per action, matching the 3-second abandonment threshold. [B] |

| Session duration T | 240 s | 5 x (45 s think + 3 s response) = 240 s; Similarweb reports 3:54 = 234 s (3P). Semrush reports 8:28-8:43, so see the sensitivity note below. [D, 3P] |

| HTTP requests per action R | 6 | 1 HTML document + ~2 AJAX/API calls + ~3 uncached assets; static assets assumed served by CDN. Mobile pages average >200 requests including ads (B), but most are CDN or third party. [E] |

| Busy-hour share | 8% of daily | A typical retail evening peak holds 8-10% of daily traffic; 8% = 1.92x the average hour (100%/24 = 4.17%). [E] |

| February multiplier | 3.0x | Reported orders rise from 1,000-2,000 to 5,000-6,000 books/day (3-4x, V). A 2023 Rokomari statement reported +66.7% orders in 20 days of Feb vs the month before (V). 3x is a conservative design point between these. [V, E] |

Sensitivity: if the Semrush session length (510 s) were used instead of 240 s, concurrency N = λ x T would rise 2.1x (Normal 850, Peak 2,550 users) while RPS stays unchanged. The lower value is used so that test virtual users stay realistic for a lab environment; the RPS targets are the primary load driver.

### 8.1.2 User Activity Distribution

Shares are percentages of all user actions (transactions) per session; 100 sessions produce 500 actions (5.0 per session). The distribution is identical in all scenarios so that scaling changes volume only, not behaviour.

| Activity | Share % | Per 100 sessions | Think time (s) | Justification |

| --- | --- | --- | --- | --- |

| Homepage | 11.00 | 55 | 15 | Direct visits (30.69% of traffic, 3P) land on home; ~55 home views per 100 sessions. Home is a light, heavily cached page, so a short 15 s dwell before the next click. [3P/E] |

| Campaign / offer landing page | 5.00 | 25 | 30 | Book-fair, trade-fair and discount pages (Nagad-Rokomari fairs 2022-23, Online Trade Fair 2025: V). 25 views per 100 sessions. [V/E] |

| Category / listing browse (filter, sort, pagination) | 18.00 | 90 | 40 | Shoppers browse by category, author, publisher, then refine. 0.9 listing views per session. [E] |

| Keyword search (with autosuggest) | 14.00 | 70 | 30 | Large catalogue (>200,000 titles, V) makes search a primary entry point; 0.7 searches per session. [V/E] |

| Product (book) detail view, incl. reviews and Look Inside | 40.00 | 200 | 65 | Dominant page type: 2.0 detail views per session; Google organic (52%, 3P) lands directly on book pages. Longest think time: users read description and reviews. [3P/E] |

| Login (fresh authentication) | 1.25 | 6.25 | 20 | 25% of sessions authenticated x 25% of those need a fresh login (rest hold a token or cookie) = 6.25 per 100 sessions. [E] |

| Add to cart | 1.50 | 7.5 | 10 | 5% of sessions add to cart (B: global ~6%, APAC ~5%) x 1.5 items = 7.5 per 100 sessions. Quick click action. [B/E] |

| View cart | 1.00 | 5 | 25 | 5 per 100 sessions: every add-to-cart session reviews the cart once. [E] |

| Begin checkout (address, delivery, payment choice) | 0.50 | 2.5 | 90 | 50% of cart sessions start checkout = 2.5 per 100 sessions. Form entry gives the longest think time (90 s). [E] |

| Place order and confirmation | 0.25 | 1.25 | 20 | 50% of checkout starts complete = 1.25 per 100 sessions (overall conversion 1.25%). Payment-gateway hop is stubbed. [E] |

| Account / order tracking / wishlist | 7.50 | 37.5 | 40 | 25 authenticated sessions x 1.5 account views = 37.5 per 100 sessions; order tracking is frequent for cash-on-delivery customers. [E] |

| Total | 100.00 | 500.0 | 44.7 avg | Weighted mean think time = SUM(share x think) / 100 = 44.7 s, used as 45 s. |

Think times are modelled as random values (uniform 0.5 to 1.5 times the mean) rather than constants, to avoid synchronized request waves. This is an engineering estimate, not an observed Rokomari behavior.

### 8.1.3 Load Scenarios: Normal, Peak and Stress

| Parameter | Normal | Peak | Stress (2x peak) | Justification |

| --- | --- | --- | --- | --- |

| Daily sessions | 75,000 | 225,000 | 225,000 (day base) | Normal = 60,000 x 1.25. Peak = 75,000 x 3 (February/book-fair day). Stress keeps the Peak day and doubles the busy-hour rate. |

| Busy-hour sessions | 6,000 (8%) | 18,000 (8%) | 36,000 (2x peak) | Daily sessions x 8%; stress = 2 x 18,000. A 200% stress target is a common capacity-planning margin (flash campaigns, unplanned viral demand). [E] |

| Arrival rate λ (sessions/s) | 1.67 | 5.00 | 10.00 | Sessions per hour / 3,600. |

| Session duration T | 240 s | 240 s | 240 s | See 8.1.1. |

| Concurrent users N = λT | 400 | 1,200 | 2,400 | 1.667 x 240 = 400; 5.0 x 240 = 1,200; 10.0 x 240 = 2,400 (Little's Law). |

| Transactions/s = λ x 5 | 8.33 | 25.00 | 50.00 | Five user actions per session. |

| HTTP requests/s = TPS x 6 | 50 | 150 | 300 | Six origin requests per action; equals N x P x R / T (400 x 5 x 6 / 240 = 50). |

| Orders per busy hour | 75 | 225 | 450 | Busy-hour sessions x 1.25% conversion. |

| Orders / books per day | 938 / 1,875 | 2,813 / 5,625 | same as Peak day | Sessions x 1.25% x 2 books per order. Normal and Peak fall inside the reported 1,000-2,000 and 5,000-6,000 books/day ranges (V). [D] |

| Ramp-up | 10 min | 20 min | 20 min to 100%, then steps | Ramp >= 2.5 x T (10 min = 600 s = 2.5 x 240 s) so the system reaches steady state; Peak ramp = 5 x T for cache warm-up. Rate: 400/10 = 40 VU/min; 1,200/20 = 60 VU/min. |

| Steady state | 60 min | 60 min | 10 min at 100% + 4 steps x 10 min | 60 min = 15 full session turnovers (3,600 / 240) for stable percentiles and one real peak hour. |

| Ramp-down | 5 min | 10 min | 10 min | Lets in-flight sessions complete; longer after higher load to observe recovery. |

| Total duration | 75 min | 90 min | 100 min | Normal 10+60+5; Peak 20+60+10; Stress 20 + 10 + 4x(5 ramp + 10 hold) + 10. |

Stress-test step profile (peak = 100%)

| Step | Load vs peak | λ (sessions/s) | Concurrent users | HTTP RPS | Hold |

| --- | --- | --- | --- | --- | --- |

| S0 | 100% | 5.00 | 1,200 | 150 | 10 min |

| S1 | 125% | 6.25 | 1,500 | 188 | 5 min ramp + 10 min |

| S2 | 150% | 7.50 | 1,800 | 225 | 5 min ramp + 10 min |

| S3 | 175% | 8.75 | 2,100 | 263 | 5 min ramp + 10 min |

| S4 | 200% | 10.00 | 2,400 | 300 | 5 min ramp + 10 min |

Exit criteria for the breakpoint (estimated SLOs, see 8.1.6): stop the step ramp when p95 response exceeds 3 s for 5 consecutive minutes or the error rate exceeds 2%. The last passing step is the capacity ceiling.

Spike scenario (campaign launch, e.g. push or SMS notification)

| Phase | Duration | Virtual users | Justification |

| --- | --- | --- | --- |

| Warm-up ramp | 10 min | 0 to 400 | Normal load reached with the same ramp rule (>= 2.5 x T). |

| Baseline hold | 5 min | 400 | Reference measurement before the spike. |

| Spike | 2 min | 400 to 2,400 | 6x normal arrival rate (= 200% of peak) within 2 minutes models a flash campaign. [E] |

| Spike hold | 10 min | 2,400 | Long enough to fill queues, connection pools and caches under burst. |

| Drop and recovery | 2 + 10 min | 2,400 to 400 | Checks whether latency and errors return to baseline after the burst. |

Total spike test duration: 10 + 5 + 2 + 10 + 2 + 10 = 39 minutes.

### 8.1.4 Throughput per Activity (transactions per second)

TPS per activity = total TPS x activity share. These are the target rates for each script or JMeter/k6 scenario.

| Activity | Normal | Peak | Stress | Check |

| --- | --- | --- | --- | --- |

| Homepage | 0.9167 | 2.75 | 5.5 |  |

| Campaign / offer landing page | 0.4167 | 1.25 | 2.5 |  |

| Category / listing browse (filter, sort, pagination) | 1.5 | 4.5 | 9 |  |

| Keyword search (with autosuggest) | 1.1667 | 3.5 | 7 |  |

| Product (book) detail view, incl. reviews and Look Inside | 3.3333 | 10 | 20 |  |

| Login (fresh authentication) | 0.1042 | 0.3125 | 0.625 |  |

| Add to cart | 0.125 | 0.375 | 0.75 |  |

| View cart | 0.0833 | 0.25 | 0.5 |  |

| Begin checkout (address, delivery, payment choice) | 0.0417 | 0.125 | 0.25 |  |

| Place order and confirmation | 0.0208 | 0.0625 | 0.125 | = λ x 1.25% |

| Account / order tracking / wishlist | 0.625 | 1.875 | 3.75 |  |

| Total | 8.33 | 25.00 | 50.00 | = λ x 5 |

### 8.1.5 Traffic Patterns: Campaigns, Book Fairs and High-Demand Periods

| Period / event | Load factor | Evidence | Use in test plan |

| --- | --- | --- | --- |

| Regular period | 1.0x (75,000 sessions/day) | Semrush: 1.67M-1.86M monthly visits in Apr- (3P). | Normal-load scenario. |

| Ekushey Boi Mela (February) | 3.0x | Rokomari orders rise from 1,000-2,000 to 5,000-6,000 books/day (V); 2023 Feb orders +66.71% vs prior month (V). visits (2.34M) exceeded (1.67M) by 1.4x (3P). | Peak-load scenario (design point). |

| Online book fair / cashback weeks | 1.5x-2.0x within the month (E) | Nagad-Rokomari online book fairs 2022-23 with cashback up to 20-21%; 25% February discount reported (V). | Covered by the Peak scenario; the stress step to 150% represents an overlapping campaign. |

| Online Trade Fair launch ( type) | Burst, 6x normal for ~10 min (E) | First Online Trade Fair with 600+ brands (V); launch bursts are not publicly measured. | Spike scenario. |

| Evening busy hour | 8% of daily (1.92x average hour) | Retail rule of thumb (E). | Applied in every scenario. |

### 8.1.6 Performance Targets (Estimated Service Levels)

| Metric | Target | Justification |

| --- | --- | --- |

| Page response, p95 (home, listing, search, product) | <= 3 s | 53% of mobile visits are abandoned after more than 3 s (B, Google). |

| Add to cart, view cart, login, p95 | <= 3 s | Same threshold; these are lighter state-changing calls. [B/E] |

| Begin checkout and place order, p95 (excluding third-party gateway) | <= 5 s | Checkout does validation and writes; users tolerate slightly more. [E] |

| Error rate (HTTP 5xx and timeouts) | < 1% Normal/Peak; < 2% Stress | Tighter bound under expected load; looser at breakpoint. [E] |

| Achieved throughput | 95% to 105% of target RPS | Confirms the generator, not the server, is not the bottleneck. [E] |

### 8.1.7 Internal Consistency Checks

| Check | Calculation | Result |

| --- | --- | --- |

| Activity mix totals 100% | 11 + 5 + 18 + 14 + 40 + 1.25 + 1.5 + 1 + 0.5 + 0.25 + 7.5 | 100.00% (pass) |

| Weighted think time | SUM(share x think) / 100 | 44.7 s, rounded to 45 s (pass) |

| Session duration | 5 x (45 + 3) | 240 s vs Similarweb 234 s (pass) |

| Purchase funnel | 5% add to cart x 50% start checkout x 50% complete | 1.25% = 'Place order' share of 100 sessions (pass) |

| Cart abandonment | 1 - (1.25% / 5%) | 75% vs Baymard average 70.22% (B), slightly conservative |

| Little's Law | N = 1.667 x 240; 5.0 x 240; 10.0 x 240 | 400; 1,200; 2,400 (pass) |

| RPS identity | N x P x R / T = 400 x 5 x 6 / 240 | 50 RPS = 1.667 x 5 x 6 (pass) |

| Order volume vs reports | 75,000 x 1.25% x 2; 225,000 x 1.25% x 2 | 1,875 and 5,625 books/day inside reported ranges (pass) |

Execution limitation: run a workload only against a staging or self-hosted replica, or scale all rates down proportionally while preserving percentages and think times. Do not generate this load against the live Rokomari site without written authorization, and stub or mock external payment gateways because they are third-party systems.

Manual Review Table

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | Weighted think time 44.7 s | Recalculated share × think time | Correct | Table 8.1.2 | Kept, rounded to 45 s |

| 2 | Concurrency 400 / 1,200 / 2,400 | Recalculated N = λ × T | Correct | Table 8.1.3 | Kept |

| 3 | Third-party traffic figures describe real Rokomari load | Checked source type | Not verifiable | Semrush / Similarweb estimates | Labelled as estimates |

## 8.2 Assumptions

Basis: V = verified public information, 3P = third-party estimate, B = industry benchmark, E = estimation.

| ID | Area | Assumed value or condition | Justification | Basis |

| --- | --- | --- | --- | --- |

| A1 | Daily and baseline traffic | 60,000 web sessions/day (1.77M/month) | Semrush May 2025 = 1.77M visits; Jul- = 1.74M-1.86M; 1.77M/30 = 59,000. | 3P [4] |

| A2 | App/API traffic | +25% over web, 75,000/day | Apps share the same backend; app traffic is absent from web-analytics estimates. Margin kept conservative for capacity planning. | E |

| A3 | Peak-hour traffic | 8% of daily sessions in the busy hour | Evening concentration typical of retail; equals 1.92x average hour (4.17%). | E |

| A4 | Seasonal peak | 3x daily sessions in February | Orders reported at 3-4x (1,000-2,000 to 5,000-6,000 books/day); 2023 statement +66.7% month on month; 3x chosen as design point. Evidence is undated press and a Rokomari statement, so actual 2026 volumes may differ. | V + E [2][6] |

| A5 | Campaign / flash spike | 6x normal for ~10 min (200% of peak) | Cashback fairs and the Online Trade Fair show that promotions occur; burst size is not published. | V (events), E (size) [6][7] |

| A6 | Guest vs authenticated users | 75% guest, 25% authenticated; 25% of authenticated sessions log in fresh | Browsing and search do not require login; login is prompted when continuing to purchase. Persistent app sessions reduce fresh logins. | E [14] |

| A7 | Pages per session | 5.0 actions | Similarweb ~4.77 pages/visit; e-commerce average 3.27 pageviews/session (B) so a browse-heavy book catalogue sits higher. | 3P + B [5][13] |

| A8 | Session duration | 240 s (sensitivity: 510 s) | Similarweb 3:54; Semrush 8:28-8:43. Lower value used; N scales linearly with T. | 3P [4][5] |

| A9 | Think time | Mean 45 s, per-activity 10-90 s | Matches ~49 s per page implied by Similarweb; longer on product pages (reading) and checkout forms (typing). | 3P + E |

| A10 | Entry points | Home 55 per 100 sessions; many sessions land on product/category pages | Google organic 52% and direct 30.69% of traffic (Semrush,). | 3P [4] |

| A11 | Catalogue and search | 200,000+ titles; 0.7 searches per session; queries in Bangla and English; popular titles/authors dominate, long tail rest | Catalogue size is public; search-heavy behaviour follows the catalogue size. Use >= 5,000 distinct product IDs and >= 2,000 search terms so that cache hit rates are not artificially high. | V (size) [1][3], E |

| A12 | Add-to-cart rate | 5% of sessions | Global benchmark ~6% (Dynamic Yield 5.98%); APAC ~5.03%. | B [13] |

| A13 | Checkout funnel | 50% of cart sessions start checkout; 50% of starts complete | Gives 25% cart-to-order = 75% abandonment vs Baymard average 70.22%; Shopify checkout completion benchmark 45%. | B + E [10][13] |

| A14 | Overall conversion | 1.25% of sessions | Below global 1.7%-2.66% benchmarks because many sessions are book-research visits; reconciles with reported daily book volumes. | B + E [13] |

| A15 | Books per order | 2.0 | Needed to convert reported books/day into orders; multiple books per order is common with a flat shipping charge. | E |

| A16 | Device mix | About 50% mobile, 50% desktop | StatCounter for Bangladesh shows near-even split in 2026 (all sites, not Rokomari). Scripts use both user-agents; mobile VUs use throttled bandwidth. | 3P [12] |

| A17 | Network latency | Client-to-server RTT 30-60 ms if hosted in Dhaka; 150-250 ms if hosted abroad | Hosting location is not published; measure baseline RTT from the load generator first and report it. | E |

| A18 | Response expectation | p95 <= 3 s for pages | 53% of mobile visits abandoned after 3 s. | B [11] |

| A19 | Infrastructure and deployment | Black-box web tier: CDN/cache, load balancer, application servers, database; external payment gateways stubbed | Rokomari's real architecture is not public; none of its internal specifications is assumed or stated. Static assets assumed CDN-served. | E |

| A20 | Requests per action | 6 origin HTTP requests | Document + AJAX + uncached assets; see 8.1.1. | E |

| A21 | Test accounts and data | 3,000 pre-seeded test accounts; unique carts per VU | Stress run needs about 1,900 fresh logins (0.3125/s x 6,000 s), pool of 3,000 avoids reuse. | D + E |

| A22 | Workload model type | Open model (constant arrival rate), random think time | Real customers arrive independently of server speed; a closed model hides overload. | E |

| A23 | Payment handling | Order placed via cash on delivery or stubbed mobile banking | Cash on delivery and mobile banking are supported (V); third-party gateway behaviour is out of scope. | V [8][9] |

### References

[1] Wikipedia, Rokomari.com. https://en.wikipedia.org/wiki/Rokomari.com

[2] The Daily Star, Online bookstores eye huge February sales (publication year not shown in retrieved excerpt). https://www.thedailystar.net/node/1697692

[3] The Business Standard, With Rokomari at the wheel, online book businesses drive ahead (2023). https://www.tbsnews.net/features/panorama/rokomari-wheel-online-book-businesses-drive-ahead-606662

[4] Semrush, rokomari.com traffic overview (May 2025 and snapshots). https://cw.semrush.com/website/rokomari.com/overview and https://ja.semrush.com/website/rokomari.com/overview

[5] Similarweb, rokomari.com (; metrics are estimates and the excerpt also lists unrelated sites). https://www.similarweb.com/de/website/rokomari.com/competitors

[6] Dhaka Tribune, Nagad-Rokomari online book fair to continue (2023). https://www.dhakatribune.com/amp/business/282201/nagad-rokomari-online-book-fair-to-continue-for; TBS, Nagad-Rokomari Online Book Fair 2022. https://www.tbsnews.net/node/366457

[7] The Financial Express, Rokomari.com launches Bangladesh's first online trade fair (12). https://today.thefinancialexpress.com.bd/tech-express/rokomaricom-launches-bangladeshs-first-online-trade-fair-1736694864

[8] Apple App Store, Rokomari: Trusted Online Store. https://apps.apple.com/us/app/id1493045502

[9] MWM app profile, Rokomari: Trusted Online Store (screens: payment selection, order tracking, Look Inside). https://mwm.ai/apps/rokomari-trusted-online-store/1493045502

[10] Baymard Institute, Cart abandonment rate statistics (average 70.22%). https://baymard.com/lists/cart-abandonment-rate

[11] Google, The need for mobile speed (53% abandon after 3 s). https://blog.google/products/admanager/the-need-for-mobile-speed/

[12] StatCounter Global Stats, Desktop vs Mobile market share in Bangladesh. https://gs.statcounter.com/platform-market-share/desktop-mobile/bangladesh

[13] Benchmarks: Blend Commerce (IRP 1.70%, Dynamic Yield 2.66% conversion, 5.98% add-to-cart). https://blendcommerce.com/en-gb/blogs/shopify/ecommerce-conversion-rate-benchmarks-2025; ClickPost (APAC add-to-cart ~5.03%). https://www.clickpost.ai/blog/add-to-cart-conversion-rates-by-industry; OptiMonk (3.27 pageviews per session). https://optimonk.com/ecommerce-conversion-rate-optimization-statistics

[14] Rokomari.com, user questions page showing login prompt in cart flow. https://www.rokomari.com/questions/204947

[15] J. D. C. Little, A proof for the queuing formula L = λW, Operations Research 9(3), 1961 (Little's Law; textbook result, no URL retrieved).

# 9 Task 8 — Load Test Script and Results

## 9.1 Prompt, script and Manual Review Table

The reviewed test plan is ST421_Rokomari_Load_Test.jmx (JMeter 5.6.3), with raw samples and a generated dashboard in run_20261211_01. The plan configures one virtual user, a 1-second ramp-up, three iterations, and a 3-second Constant Timer; each iteration makes GET requests to Search, Homepage, and Product Details. The plan also defines 5-second connect and 10-second response timeouts.

Target reconciliation: the original JMX had a conflicting TARGET_HOST default of 127.0.0.1:8000, while its HTTP Request Defaults and every URL in results.jtl identified https://www.rokomari.com. The run is therefore reported as live-site traffic, not a local-mock run. The JMX default has now been corrected to www.rokomari.com over HTTPS, but this historical run and the corrected JMX must not be treated as proof of written authorization.

Manual evidence reconciliation (not an AI-output review; the saved Manual_Review_Table.md is empty):

| Review item | Evidence and observation | Assessment |

| --- | --- | --- |

| Workload | JMX and supplied Thread Group screenshot: 1 VU, 1-second ramp-up, 3 loops, 3-second timer. | Verified |

| Target | JTL URLs show HTTPS requests to www.rokomari.com; the JMX conflicting localhost default was corrected. | Live target; mismatch reconciled |

| Results | Nine JTL rows; each is HTTP 200 and marked successful; dashboard reports 0 errors. | Reconciled |

| Prompt / review provenance | The original AI_Prompt.md, Manual_Review_Table.md, interpretation.md, corrected_conclusion.md, and metrics.csv were zero bytes. Replacement records now state that the prompt and original AI output cannot be reconstructed. | Historical provenance not preserved; manual records added |

Figure 9.1. Supplied JMeter Thread Group configuration for run_20261211_01 (cropped to show the workload settings).

### Earlier run_03: local-mock script validation and prior AI review (separate execution)

The following records are retained from the earlier run_03 evidence. They describe a loopback mock only and do not describe run_20261211_01 or Rokomari performance.

| Setting | Value |

| --- | --- |

| Target | LOCAL_MOCK, 127.0.0.1:8080 |

| Users / ramp-up / loops | 1 / 1 s / 1 |

| Think time | 1,000 ms |

| Requests | GET / and GET /search?q=Himu |

| Guard | BeanShell check rejects non-loopback mock hosts |

The three verdicts below concern the earlier run_03 AI-generated claims. The current-run evidence reconciliation above is not included in the Task 9 accepted/modified/rejected counts.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |

| --- | --- | --- | --- | --- | --- |

| 1 | JMX runs on Java 27 with Groovy sampler | Ran JMeter CLI | Wrong | run_01 and run_02 logs (run_01: argument quoting; run_02: Groovy incompatibility) | Switched to BeanShell; run_03 passed |

| 2 | Mock results show Rokomari performance | Checked target host in JTL | Wrong | 127.0.0.1 only | Restricted to script validation |

| 3 | Script guard prevents unauthorised use | Read the guard logic | Partly correct | JMX | Written authorisation still required |

## 9.2 Run results (p50 / p95 / p99, throughput, errors)

All nine raw JTL samples were recalculated and cross-checked against statistics.json and the supplied JMeter result screenshots. The dashboard throughput is shown as recorded; the fixed 3-second timer and one-user workload make it unsuitable as a capacity estimate.

| Metric | Verified result | Metric | Verified result |

| --- | --- | --- | --- |

| Samples | 9 | HTTP 200 | 9 / 9 |

| Errors | 0 / 9 (0%) | Mean | 318.6 ms |

| p50 | 236 ms | p95 | 454 ms |

| p99 | 454 ms | Throughput | 0.3345 req/s (20.1/min) |

Per-sampler response times (three samples per endpoint):

| Sampler | n | Mean (ms) | Observed min-max (ms) | Errors |

| --- | --- | --- | --- | --- |

| Search | 3 | 287.3 | 217-427 | 0 |

| Homepage | 3 | 440.7 | 417-454 | 0 |

| Product details | 3 | 227.7 | 222-236 | 0 |

| Total | 9 | 318.6 | 217-454 | 0 |

The p95 and p99 values equal the largest observed response time in this nine-sample run. With such a small sample, they are descriptive of this run only and should not be generalized to normal or peak traffic.

Figure 9.2. Mean response time and observed range by endpoint, calculated from the nine raw JTL samples.

Figure 9.3. Supplied JMeter Aggregate Report screenshot; the TOTAL row shows nine samples and zero errors.

Figure 9.4. Supplied JMeter View Results in Table screenshot showing the nine individual samples.

### Additional dashboard trends and findings (run_20261211_01)

The Response Times Over Time plot matches the nine JTL samples: Search was 427, 217, and 218 ms; Homepage was 454, 451, and 417 ms; Product Details was 222, 236, and 225 ms. The first Search sample is higher than its two later samples, but three observations per sampler are insufficient to establish a trend or its cause.

The Latencies Over Time plot shows Search at 361, 154, and 150 ms; Homepage at 244, 236, and 219 ms; and Product Details at 168, 183, and 174 ms. Latency is a separate JMeter measure from total elapsed response time, so the two series should not be treated as interchangeable.

The Bytes Throughput Over Time chart has short peaks near 1.1 million received bytes per second in its 2-second bins. These coincide with large Homepage responses (about 2.16-2.19 MB each in the JTL); they indicate brief response-byte bursts, not sustained network or application capacity.

Both percentile visuals are based on only nine successful samples (three per route). Their step changes and overlapping percentile lines reflect this sparse sample, not stable tail-latency behavior. The JMeter per-sampler percentile values are summarized below; p95/p99 equal each route's largest observed sample.

| Sampler | n | p50 (ms) | p95 (ms) | p99 (ms) |

| --- | --- | --- | --- | --- |

| Search | 3 | 218 | 427 | 427 |

| Homepage | 3 | 451 | 454 | 454 |

| Product Details | 3 | 225 | 236 | 236 |

| Total | 9 | 236 | 454 | 454 |

Treat all percentiles here as descriptive of this one run only; the low sample count makes them unsuitable for service-level or capacity conclusions.

Figure 9.5. JMeter dashboard Response Times Over Time (2-second granularity).

Figure 9.6. JMeter Response Time Percentiles Over Time for successful responses.

Figure 9.7. JMeter Bytes Throughput Over Time; peaks are short dashboard bins, not sustained bandwidth.

Figure 9.8. JMeter Latencies Over Time by sampler.

Figure 9.9. JMeter Response Time Percentiles by sampler.

### Earlier run_03 results (local mock; not combined with run_20261211_01)

These two-sample metrics are retained for script-validation history only; they are not Rokomari response-time or capacity measurements.

| Metric | run_03 (local mock) |

| --- | --- |

| Samples / passed | 2 / 2 |

| Error rate | 0.00% |

| p50 | 18.5 ms |

| p95 | 34.0 ms |

| p99 | 34.0 ms |

| Min / max | 3 ms / 34 ms |

| Throughput | 1.912 requests/s (dashboard); 0.9/s (CLI summary) |

## 9.3 AI interpretation and my corrected conclusion

AI interpretation provenance: the original AI_Prompt.md, interpretation.md, and corrected_conclusion.md files were empty, so no exact prompt or original AI analysis can be attributed. Replacement records were created, and the conclusion below is a manual reconciliation of the non-empty JMX, JTL, dashboard statistics, and screenshots.

Corrected conclusion: the supplied run_20261211_01 evidence contradicts the earlier Section 9 wording that this run used a local mock and sent no Rokomari traffic. The JTL records nine GET requests to the live public Rokomari site, all returning HTTP 200 with no recorded assertion or request errors. This establishes only the outcomes and timings of these nine requests under one virtual user and a fixed timer. It does not establish typical latency, production reliability, capacity, bottlenecks, or performance under concurrent load. The earlier run_03 local-mock result described above and in Appendix C is a separate execution and must not be combined with these metrics. The artifacts do not establish whether written authorization existed; no further live-site testing should be undertaken without documented authorization.

# 10 Task 9 — Manual Review Report

## 10.1 Review summary table (accepted / modified / rejected / added)

Counted from the Manual Review Tables in Sections 2–9: Correct = accepted; Partly correct = modified; Wrong or Invented = rejected; Missed by AI = added. Task 5 counts individual threats from Table 6.3b and 6.2.

Student confirmation: the student reports reviewing and confirming all verdicts and dispositions presented in Sections 2–9. This confirms the review decisions, not additional testing or proof of exploitability; the evidence limitations stated in each section remain.

| Task | Accepted | Modified | Rejected | Added | Not verifiable / other |

| --- | --- | --- | --- | --- | --- |

| Task 1 | 2 | 3 | 0 | 3 | 3 |

| Task 2 | 2 | 4 | 3 | 0 | 0 |

| Task 3 | 4 | 0 | 0 | 0 | 0 |

| Task 4 | 2 | 1 | 3 | 0 | 2 |

| Task 5 | 8 | 2 | 2 | 3 | 9 duplicates |

| Task 6 | 0 | 3 | 0 | 0 | 0 |

| Task 7 | 2 | 0 | 0 | 0 | 1 |

| Task 8 | 0 | 1 | 2 | 0 | 0 |

| Total | 20 | 14 | 10 | 6 | 15 (incl. duplicates) |

## 10.2 Top 5 AI mistakes

| # | AI mistake | Impact | How found / fixed |

| --- | --- | --- | --- |

| 1 | Search assertion passed on any long page | A broken search could pass | Code review; stronger assertion |

| 2 | Route guard matched exact paths only | Protected subpaths could be opened | AI-REV-001 review; CHG-01 |

| 3 | Weak no-results BDD step | False pass | CHG-03 |

| 4 | Groovy sampler incompatible with Java 27 | Load script failed to run | run_02 log; BeanShell |

| 5 | Threat list included plaintext card storage and server theft | Unsupported, out-of-scope threats | Manual review; rejected |

## 10.3 My review checklist

The following checklist was prepared for this report review. It summarizes the checks actually applied by the repository and report reconciliation; it is not presented as the student's original historical checklist.

| Review question | How it was applied | Status | Evidence |

| --- | --- | --- | --- |

| Is each claim backed by a log, screenshot, report or source file? | Final claims were checked against JUnit, JTL, screenshots, reports, source code or explicit non-evidence labels. Unsupported, missing or conflicting items were narrowed or removed. | Partly verified | Task 3 mutation logs; Task 4 JUnit and JSON summaries; Task 6 ZAP reports and screenshots; Task 8 JMX, JTL and dashboards |

| Is it observed, assumed, estimated or unknown? | The report separates source-observed facts from assumptions and unverified matters, and does not elevate a design estimate into a result. | Verified | Repository-wide reconciliation and the limitations in Sections 5, 6 and 9 |

| Can the assertion fail? Has the test been broken on purpose? | The production-navigation safety parameter test was given a wrong public-homepage expectation and failed as designed. It was then restored and rerun. | Verified | `automation/evidence/task3/test_the_test/{baseline.txt,mutation.txt,restored.txt}` and the final 11-pass safety run |

| Is the action read-only and authorised? | Public browser/search actions and local/mock/offline checks were kept read-only or non-live. Written authorization was not established for the live JMeter run or active security work. | Mixed: read-only scope verified; authorization unverified | Production-safety policy and guard; JTL live target evidence; ZAP passive-session evidence; no preserved written authorization |

| Are failed runs kept and reported? | Preserved failures and discrepancies were retained with context rather than deleted or converted to passes. Historical failure separation was maintained. | Verified | Task 3 mutation output; API-BS-04 failure evidence; Task 8 run_01 and run_03 separation; ZAP report conflicts |

Checklist result: five report-review questions were checked across the available repository evidence. The claim-evidence and failure-preservation checks are supported, the observed/assumed classification is applied consistently, the mutation check is reproduced, and authorization remains a limitation until written approval is supplied.

## 10.4 Time log

| Task | Date | Hours |

| --- | --- | --- |

| Task 1 | NOT PROVIDED | NOT PROVIDED |

| Task 2 | NOT PROVIDED | NOT PROVIDED |

| Task 3 | NOT PROVIDED | NOT PROVIDED |

| Task 4 | NOT PROVIDED | NOT PROVIDED |

| Task 5 | NOT PROVIDED | NOT PROVIDED |

| Task 6 | NOT PROVIDED | NOT PROVIDED |

| Task 7 | NOT PROVIDED | NOT PROVIDED |

| Task 8 | NOT PROVIDED | NOT PROVIDED |

| Task 9 | NOT PROVIDED | NOT PROVIDED |

## 10.5 Reflection

AI helped most with drafting code, review comments, threat ideas and calculations. It was weakest where it wrote assertions that could not fail, assumed things about a system it could not see, or produced results that looked broader than the evidence. Checking against runs and logs changed the outcome in several places. I also learned to save prompts and answers at the time, because some could not be recovered.

Reflection status: the text before this label summarizes the evidence and lessons observed in the project record, but it is not yet confirmed as the student's own original wording. Replace it with a first-person reflection based on the student's actual time, decisions, mistakes, and learning.

# 11 AI Usage Policy for a QA Team (5 rules)

| Rule (proposed policy) | Problem it comes from |

| --- | --- |

| 1. Save every prompt and answer when it is used. | Task 1 and Task 8 prompts could not be recovered. |

| 2. No AI-written assertion is accepted until it has been seen to fail. | Search test passed on any page longer than 100 characters. |

| 3. No active scan or load against a system without written authorisation. | Rokomari is live production; Task 6 and real load were not possible. |

| 4. Mock or smoke results are never reported as system performance. | 2-request mock run produced p95/p99 figures. |

| 5. A person checks each AI claim against evidence before it enters a report. | 503-cause and flake hypotheses were not supported. |

1. Verify every AI claim against executable code, logs, reports, screenshots, or cited sources; never convert a plausible suggestion into an observed fact.
2. Preserve exact prompts and AI responses, with date, assistant identity, chat link or archive, and clearly separate later reconstructed analysis from original output.
3. Retain failures, mutation tests, blocked scenarios, and evidence conflicts; do not remove or rewrite unfavorable results to improve the report.
4. Label every statement as observed, student interpretation, AI suggestion, estimate, assumption, or unavailable evidence.
5. Require written authorization, an approved staging/test environment, and production-safety controls before account actions, load testing, or active security testing.

# 12 Conclusion

This project reviewed three selected areas: public search, author/publisher filtering, and registration/login. Public browser evidence was available for search and public-page reconnaissance; registration/login remained account-sensitive and unexecuted. Two preserved 9 December 2026 BDD architecture runs collected 7 tests and passed all 7, with 5 browser-backed checks and 2 production-safety checks. Threat modeling produced 21 final rated threats and 21 designed test cases, but the security tests were not executed. ZAP artifacts exist, but the Markdown summary and host-specific JSON risk counts conflict and the scan mode and authorization remain unverified. The workload model is theoretical and was not executed. Task 8 has two separate evidence sets: run_20261211_01 contains nine successful live-site GET samples (318.6 ms mean, 236 ms p50, 454 ms p95/p99, 0.3345 requests/s, zero errors) and run_03 contains two successful local-mock requests for script validation. Neither sample establishes Rokomari capacity or general production reliability. The project shows that AI was useful for breadth and drafting, but every result, prompt, mutation, failure, and security/load conclusion required evidence review before retention.

# Repository-wide evidence audit reconciliation

Completed 11 December 2026. The repository-wide reconciliation preserves the following evidence boundaries: the 46-scenario human-first list is a candidate baseline, not 46 executed tests; the automation project collected 26 tests, while preserved BDD architecture evidence concerns 7 final wrappers (5 browser-backed and 2 production-safety checks); the separate production-safety oracle was repaired so `/` is allowed and protected routes remain blocked, followed by a final offline run; ZAP records conflict across the Markdown summary (1 High and 9 Medium), the HTML/UI aggregate (53 alert entries across 34 origins: 1 High, 9 Medium, 11 Low, 32 Informational), and the www.rokomari.com JSON scope (6 Medium alert types across 18 instances), so they are reconciled but not combined or treated as confirmed vulnerabilities; Task 8 live-run evidence contains 9 JTL samples and Task 8 local-mock evidence contains 2 samples, and both remain separate from capacity claims. This reconciliation is based on repository artifacts and does not establish written authorization, staging validation, account behavior, server-side monitoring, or production capacity.

# Appendix A — Prompts and source register

| Prompt ID | Task | Original location | Appendix status | Referenced in report |

| --- | --- | --- | --- | --- |

| P1 | Task 1 - Requirement Analysis | Later Claude session; exact original chat not preserved | Reconstructed prompt; not an exact original | Section 2.3; Tables 2.5 and 2.6 |

| P2 | Task 2 - Automation Implementation | ST421_Automation_Testing_Implementation_CODEX_Prompt.md | Preserved prompt file | Section 3.1 |

| P3 | Task 2 - BDD Automation | ST421_Rokomari_BDD_Automation_Copilot_Prompt.md | Preserved prompt file; exact sent chat/version not preserved | Section 3.1 |

| P4 | Task 2 - API Automation | automation/api testing/prompt.md | Preserved prompt file | Task 2 API test evidence |

| P5 | Task 3 - AI Code Review | automation/docs/task 3 AI code review/task3_ai_review_prompt.md | Preserved exact prompt file | Section 4.1 |

| P6 | Task 5 - Threat Modeling | Rokomari_Threat_Modeling.docx and the preserved threat-model record | Prompt text preserved; original chat link not preserved | Section 6.3 |

| P7 | Task 8 - JMeter Load Testing | No source file or chat link found | Missing original; reconstructed multidisciplinary prompt added | Section 9.1; Appendix A |

| P8 | Final Report Preparation | Copilot_Instructions_ST421_Report.md and the report-writing session | Preserved report-preparation prompt; exact chat provenance limited | Appendix A; report reconstruction only |

Evidence status: P1 is a later reconstructed record and must not be treated as an exact original prompt. P2–P6 are linked to preserved repository prompt or threat-model records, but their exact chat/message provenance is still limited where an original chat is not preserved. P7 is missing; no exact Task 8 prompt or chat link is available. P8 is a report-preparation prompt, not evidence of test execution.

### P1: Requirement analysis — reconstructed prompt (NOT the original chat)

Provenance warning: This prompt is a reconstruction created from the preserved Task 1 requirements and the report's evidence record. It must not be presented as an exact historical prompt or chat transcript.

You are a QA analyst. The application is Rokomari.com, a public Bangladeshi online bookstore. Analyse these requirements. US-1: As a customer, I want to create an account and log in securely so that I can access personalised services.
US-2: As a customer, I want to search for a book so that I can find relevant catalogue items.
US-3: As a customer, I want to filter the catalogue by author or publisher so that I can narrow results.
BR-1: Search and filters must return relevant items or an accurate empty state.
BR-2: Account operations must be approved, state-safe and validated in an authorised environment.
BR-3: Live public tests must not change account, cart, checkout, payment or order state. Give:
1. Acceptance criteria, numbered AI-AC1, AI-AC2,... (at most 12).
2. Test scenarios, numbered AI-S1, AI-S2,... (at most 20), each with its expected result.
3. Assumptions you made.

### P6: Threat modelling (STRIDE)

Prompt: "Act as an application-security analyst. Below is the data-flow diagram of an online bookstore (elements E1–E6, P1–P7, D1–D5, flows F1–F21, trust boundaries TB1–TB3). Apply STRIDE to each element and to every flow that crosses a trust boundary. For each threat give the element, the STRIDE category and a one-sentence description. Be specific to this system, not a generic OWASP list."

### P2: ST421_Automation_Testing_Implementation_CODEX_Prompt.md

# ST421 Automation Testing Implementation Prompt by CODEX Copy this prompt into the coding agent that can access the Rokomari.com project workspace. ```text
Act as a senior test automation engineer. Implement a maintainable Playwright automation suite for the Rokomari.com features described in the ST421 report. Work in the existing repository and follow its language, package manager, formatting, and coding conventions. Do not overwrite or replace existing project configuration without first explaining why and preserving unrelated settings. ## Read these sources first - ST421_Report_Draft.md
- ST421_Human_First_Scenario_List.md
- The existing repository source, package/configuration files, and any project instructions (such as AGENTS.md or README files). The report defines three provisional feature areas and 46 candidate scenarios:
- Registration and login: REG-01–REG-08 and LOG-01–LOG-09.
- Book search: SRCH-01–SRCH-14.
- Author/publisher filtering: FIL-01–FIL-15. These are candidate scenarios, not verified application requirements or executed results. The report names Playwright and Chrome on Windows 11, but does not establish versions, a source-code project, actual registration fields, password policy, selectors, filter behavior, or test credentials. Do not claim those details are known until inspected or supplied. ## Clarify blockers before implementation Inspect the repository first. If there is no application source code, determine whether this is an external-site-only test suite or whether the user intended a different project. Ask concise questions for information needed to proceed, such as:
- Which environment should tests target (local/staging/production), and what is its base URL?
- What safe test account or approved credential mechanism should be used for login tests?
- Is account creation permitted in that environment, and how should test accounts/data be cleaned up?
- Should the project use TypeScript or JavaScript if the repository does not indicate a choice? Do not ask the user to paste secrets into source files or chat. Prefer environment variables or the repository's existing secret manager. You may implement non-authenticated search/filter tests and scaffolding while credential-dependent answers are pending. Do not execute production account creation, account mutation, checkout, purchases, or other irreversible actions. Keep live-site test traffic low and sequential unless the user explicitly approves otherwise. ## Implementation requirements 1. Follow the existing stack. If no automation setup exists and the user has approved the target and stack, use Playwright Test with the smallest suitable configuration. Pin or respect package versions using the repository's package manager; do not claim an installed browser/version until verified.
2. Organize tests by feature and use descriptive test names that retain the report's scenario IDs (for example, `[SRCH-01] exact title search`). Maintain a traceability map from every implemented scenario to its source ID and mark unsupported or blocked scenarios explicitly. Do not force implementation of a scenario whose behavior or safe data is unknown.
3. Use resilient locators in this order where available: accessible role/name, label, placeholder, then a documented test ID. Avoid brittle CSS chains, generated classes, positional selectors, and XPath unless no stable alternative exists. Do not invent selectors; inspect the actual UI and document any chosen locator assumptions.
4. Use isolated browser contexts and test fixtures. Keep tests independent, deterministic, and safe to rerun. Avoid shared mutable state and arbitrary sleeps; use Playwright auto-waiting and explicit condition-based assertions. Add retries only for CI diagnosis, and preserve the first failure evidence so retries do not hide flakiness.
5. Keep test data external to test logic where practical. Read credentials from environment variables, validate missing required configuration with a clear skip/block message, and ensure secrets are never logged, committed, or included in traces/screenshots. Use synthetic values for negative input cases. Do not register disposable accounts on production.
6. Use reusable helpers or page objects only where they remove real duplication; keep assertions close to each test's intent. Handle dialogs, loading states, empty results, navigation, and session state explicitly based on observed UI behavior.
7. Capture Playwright trace on first retry or failure, plus screenshots and useful logs on failure. Configure a readable HTML report and concise console output. Ensure artifacts avoid credentials and personal data. Add ignore rules for generated reports, browser artifacts, and secret files.
8. Make the suite runnable with documented commands for setup, installing browsers, running all tests, running one feature, and opening the report. Include a safe local/CI configuration example without real secrets. If CI configuration exists, integrate with it without exposing secrets; otherwise provide a suggested workflow only if appropriate to this repository.
9. Add accessibility-minded assertions for labels/names and keyboard-operable controls where practical, without turning this functional suite into an unsupported claim of full accessibility conformance.
10. Do not add performance/load testing with JMeter as part of this UI suite. The report lists JMeter separately; load testing needs a separately approved target, workload, and safeguards. ## Scenario behavior and evidence - Observe actual site behavior before writing expected assertions. Keep expectations aligned with observed behavior and the provisional report; flag mismatches for review instead of silently changing requirements.
- Treat conditional scenarios (password confirmation, combined/multiple filters, pagination, spelling correction) as conditional: implement only if the UI supports them, otherwise mark `Not supported` or `Not verified` with evidence.
- Search tests should use stable, known catalogue terms where possible. Avoid asserting fragile ranking/order unless the report or verified requirement specifies it. Check relevance using clearly stated, observable criteria.
- Filter tests should verify selected filter state and that visible products satisfy the selected author/publisher when the UI exposes enough information. Do not infer correctness from a success toast alone.
- Authentication tests must not hard-code credentials. Separate positive login from registration. Negative cases must not lock accounts or trigger excessive attempts; keep attempts minimal and approved.
- For each test case, preserve or generate the report's schema fields: `test_case_id`, `title`, `description`, `preconditions`, `test_steps`, `test_data` (without secrets), `expected_result`, `actual_result`, `status`, and `priority`. Store a concise traceability/test-case document in the project if useful. Before execution, status is `Pending`; never fabricate actual results or pass/fail evidence.
- Separate implementation status from execution status. Only report tests as passed after they were actually run and evidence was inspected. ## Work process and final response 1. Summarize repository structure and identify blockers before choosing a framework or changing files.
2. Implement the agreed suite and supporting configuration/documentation, keeping changes focused.
3. Review the diff for secrets, destructive behavior, brittle selectors, and untraceable scenarios.
4. Do not run tests unless the user asks for verification or test execution. If they do, run only against the approved target and report exact commands, outcomes, skipped/blocked scenarios, and artifact locations.
5. In your final response, list changed files, implemented scenario IDs, intentionally deferred items and why, setup/run commands, and any user answers still required. Be explicit that no execution result is established if tests were not run.
``` ## Notes on scope This prompt is based on `ST421_Report_Draft.md` and `ST421_Human_First_Scenario_List.md`. It treats their requirements as provisional and preserves the report's evidence limitations. Resolve the target environment, test account policy, and source-project availability before running tests that can change account state.

### P3: ST421_Rokomari_BDD_Automation_Copilot_Prompt.md

# Master Prompt: Implement BDD Automation for 46 Rokomari Human-First Test Scenarios ## 1. ROLE Act as a Senior SDET, BDD Automation Architect, Python Test Automation Engineer, Playwright Specialist, QA Lead, and Independent Code Reviewer. Extend the existing ST421 Task 2 automation project to implement maintainable, reliable, traceable, evidence-backed automated tests for the 46 human-first Rokomari.com scenarios. Work inside the existing VS Code workspace. Inspect the repository before changing it. Implement the work, execute only authorized and safe tests, collect genuine evidence, and document actual results. ## 2. PROJECT CONTEXT AND STACK - Course: ST421 — Testing with Generative AI, Daffodil International University
- Application Under Test: https://www.rokomari.com
- Architecture: BDD + Page Object Model
- Language: Python
- Browser automation: Playwright
- Test runner: pytest
- Specification: Gherkin
- BDD integration: pytest-bdd, if compatible with the existing project | Layer | Technology |
| ------------------ | ------------------------------------------------- |
| BDD specification | Gherkin |
| Language | Python |
| Browser automation | Playwright |
| Test runner | pytest |
| BDD integration | pytest-bdd, subject to compatibility |
| Design pattern | Page Object Model |
| Test data | Externalized fixtures/configuration |
| Evidence | Screenshots, logs, traces, reports |
| Reporting | Existing solution; otherwise evaluate pytest-html | Do not install dependencies or replace architecture before inspecting what already exists. Reuse compatible components and preserve working tests. ## 3. AUTHORITATIVE SCENARIO SOURCE Locate and read the complete file: `ST421_Task1_Human_First_Scenario_List.md` It is the authoritative source for all 46 scenarios. Preserve every ID, title, objective, and expected behavior. Do not silently rewrite expectations or invent additional requirements. Expected distribution: | Group | IDs | Count |
| -------------------------- | ------------------ | -----------: |
| Registration | REG-01 to REG-08 | 8 |
| Login | LOG-01 to LOG-09 | 9 |
| Search | SRCH-01 to SRCH-14 | 14 |
| Author/publisher filtering | FIL-01 to FIL-15 | 15 |
| **Total** | | **46** | For every source scenario, record its ID, title, expected behavior, Gherkin location, implementation status, execution status, evidence path, failure/limitation, and review status. Every source scenario must appear exactly once in the traceability matrix. If the source file is missing or incomplete, stop scenario implementation and report what is missing. Do not reconstruct it from memory. Do not modify the source file unless explicitly authorized. ## 4. PHASE 0 — REPOSITORY AND ENVIRONMENT INSPECTION Before modifying files, inspect the relevant workspace and identify: - Python project structure and dependency versions
- Playwright installation and browser availability
- pytest configuration and test discovery
- Existing BDD implementation and feature files
- Existing Page Objects and step definitions
- Browser fixtures and `conftest.py`
- Test data and environment configuration
- Existing commands, reports, logs, screenshots, and traces
- Dependency management and CI configuration, if present
- Existing failures, known limitations, and working tests Inspect applicable files such as `requirements.txt`, `pyproject.toml`, `pytest.ini`, `conftest.py`, feature files, step definitions, Page Objects, and reporting configuration. Create an inspection report containing: 1. Existing project structure and architecture.
2. Components suitable for reuse.
3. Components requiring modification.
4. Missing components.
5. Dependency and compatibility findings.
6. Risks and implementation constraints.
7. A staged implementation plan. Do not restructure the project merely to match the example architecture in this prompt. Understand dependencies and impact before editing files. ## 5. PHASE 1 — APPLICATION RECONNAISSANCE Inspect the publicly accessible AUT through controlled, non-destructive exploration. Verify the actual availability and observable behavior of: - Registration and login interfaces
- Required fields and input validation
- Password rules, where observable
- Login feedback and session behavior
- Logout
- Search and search results
- Suggestions/autocomplete, if present
- Author and publisher filters
- Combined filters
- Filter clearing and no-result states Use browser inspection, DOM and accessibility information, and controlled manual exploration. Classify findings as `VERIFIED`, `OBSERVED`, `NOT_VERIFIED`, `NOT_FOUND`, `INACCESSIBLE`, `REQUIRES_AUTHORIZATION`, or `REQUIRES_TEST_ENVIRONMENT`. Do not infer backend behavior from frontend appearance. Do not claim a validation rule, UI element, URL, selector, error message, or endpoint exists unless it has been observed and supported by evidence. ### Selector strategy Prefer: 1. Accessible role and accessible name
2. Label-based locators
3. Placeholder-based locators
4. Stable test IDs
5. Stable meaningful attributes
6. CSS selectors only when necessary Avoid fragile absolute XPath, deeply nested CSS, unjustified positional selectors, dynamic styling classes, and arbitrary sleeps. Document unstable or ambiguous selectors. ## 6. PHASE 2 — PRODUCTION SAFETY Treat Rokomari.com as a third-party production system. Do not disrupt it or perform unauthorized actions. Do not: - Complete checkout, submit orders, or make payments.
- Create multiple real accounts.
- Trigger repeated OTP, email, or SMS requests.
- Perform password guessing, brute force, or intentional account lockout.
- Run high-volume or stress traffic.
- Modify or delete real customer data or accounts.
- Circumvent authentication or access controls.
- Probe private APIs or unauthorized endpoints.
- Perform destructive actions or violate site terms. ### Registration and authentication safeguards 1. Establish whether a staging environment or authorized test account is available.
2. Never create an account automatically on production.
3. Never invent credentials or use real personal information.
4. Do not automate OTP/email verification against real users.
5. Keep invalid login attempts bounded; do not trigger security defenses.
6. Do not test duplicate registration against a real account without authorization.
7. Use mocks, controlled fixtures, or staging when production execution is unsafe.
8. Mark unsafe scenarios `@manual_only` or `@requires_authorization`. A skipped test is not a passed test. Use distinct statuses: - `AUTOMATED_EXECUTED`
- `AUTOMATED_PASSED`
- `AUTOMATED_FAILED`
- `BLOCKED`
- `MANUAL_ONLY`
- `REQUIRES_AUTHORIZATION`
- `NOT_IMPLEMENTED`
- `NOT_APPLICABLE` Keep implementation status separate from execution status. ## 7. PHASE 3 — BDD AND POM ARCHITECTURE Use the existing project structure where practical. A possible structure, subject to inspection: ```text
Rokomari/
├── features/
│ ├── registration.feature
│ ├── login.feature
│ ├── search.feature
│ └── author_publisher_filter.feature
├── step_definitions/
│ ├── registration_steps.py
│ ├── login_steps.py
│ ├── search_steps.py
│ └── filter_steps.py
├── pages/
│ ├── base_page.py
│ ├── registration_page.py
│ ├── login_page.py
│ ├── home_page.py
│ ├── search_results_page.py
│ └── filter_page.py
├── tests/
│ └── conftest.py
├── test_data/
├── config/
├── utilities/
│ ├── evidence_manager.py
│ ├── logger.py
│ └── reporting.py
├── evidence/
├── reports/
├── requirements.txt
├── pytest.ini
└── README.md
``` This is illustrative, not a requirement to restructure unnecessarily. ### Gherkin - Use readable `Feature`, `Background`, `Scenario`, and `Scenario Outline` constructs.
- Use business-readable Given/When/Then steps.
- Include each original scenario ID in the scenario title or traceability tag.
- Use `Examples` only for genuine data-driven variations.
- Do not duplicate scenarios to inflate test counts.
- Keep independent scenarios separately traceable. ### Step definitions - Keep steps thin and readable.
- Delegate browser interactions to Page Objects.
- Keep assertions explicit.
- Do not embed complex browser logic or selectors in step definitions.
- Reuse steps only when their meaning remains unambiguous. ### Page Object Model - Represent meaningful pages or reusable components.
- Encapsulate locators and browser interactions.
- Keep business assertions primarily in step definitions/test-level validation.
- Avoid oversized Page Objects and duplicated locators.
- Use descriptive action methods.
- Do not create speculative methods for nonexistent UI elements. ### Fixtures and browser lifecycle - Use pytest fixtures for browser, context, page, and setup.
- Guarantee teardown after failures.
- Isolate tests and avoid execution-order dependencies.
- Use fresh contexts where appropriate.
- Make headless/headed mode configurable.
- Keep base URL and environment settings configurable. ## 8. PHASE 4 — IMPLEMENT 7 SOURCE SCENARIOS Implement the original scenarios without changing their definitions. ### Registration — REG-07 Register using an already-registered email or phone numberVerify duplicate-account preventionThe system should prevent duplicate registration and provide appropriate feedback. ### Login — LOG-01 Log in using valid credentialsVerify successful authenticationThe system should authenticate the user and provide access to the appropriate authenticated area. ### Search — SRCH-01 and SRCH-10 Search using an exact book titleVerify exact-match searchThe system should return relevant results matching the entered title. Search using a query with no matching resultsVerify no-result handlingThe system should display an appropriate no-results message or empty state. ### Author/publisher filtering — FIL-01, FIL-14 and FIL-15 Apply a valid author filterVerify author filteringThe system should display books associated with the selected author. Navigate between result pages with filters activeVerify filter persistence during paginationThe selected filters should remain applied when navigating through filtered results. Apply filters after performing a searchVerify search-and-filter interactionThe system should apply filters to the relevant search results, according to supported behavior. ### Per-scenario workflow For each scenario: 1. Read its original definition.
2. Identify preconditions, action, and observable expected outcome.
3. Identify required data.
4. Assess safety and authorization.
5. Implement the Gherkin scenario.
6. Implement/reuse step definitions and Page Objects.
7. Add meaningful assertions.
8. Execute only if safe and authorized.
9. Collect genuine evidence.
10. Update traceability. If the expected behavior cannot be validated, do not invent an assertion. Document the limitation and ask for clarification if necessary. ## 9. PHASE 5 — PROFESSIONAL AUTOMATION PRACTICES ### Reliability - Use Playwright auto-waiting and condition-based waits.
- Avoid arbitrary `time.sleep()`.
- Wait for meaningful UI states.
- Handle navigation and asynchronous rendering carefully.
- Set justified timeouts.
- Handle expected dialogs and overlays safely.
- Do not use retries to hide genuine failures. ### Test independence - Make scenarios independently executable where practical.
- Avoid execution-order dependencies and shared mutable state.
- Use controlled setup and cleanup.
- Prevent one test from corrupting subsequent tests. ### Test data and secrets - Separate data from test logic.
- Never hardcode secrets.
- Use environment variables for authorized credentials.
- Provide `.env.example` with placeholders if needed.
- Never commit `.env` or real credentials.
- Use synthetic data only where permitted.
- Document data dependencies and cleanup. ### Maintainability - Follow PEP 8.
- Use descriptive names and useful type hints.
- Avoid unnecessary abstraction and duplication.
- Keep functions/classes focused.
- Document non-obvious behavior.
- Separate configuration from test implementation. ### Diagnostics For failures, collect where applicable: - Scenario ID and test name
- Failure and assertion details
- Current URL and relevant page state
- Screenshot
- Relevant browser console errors
- Relevant network failure information, if safely available
- Execution timestamp
- Browser/environment information Never log passwords, tokens, cookies, OTPs, or secrets. ## 10. PHASE 6 — EVIDENCE COLLECTION AND REPORTING Evidence must come from actual executions. Never fabricate it. Use separate run directories, adapting to existing conventions: ```text
evidence/
├── run_01/
│ ├── screenshots/
│ ├── traces/
│ ├── logs/
│ ├── run_metadata/
│ └── results/
├── run_02/
│ ├── screenshots/
│ ├── traces/
│ ├── logs/
│ ├── run_metadata/
│ └── results/
└── summary/
``` For each executed scenario, collect as applicable: - Relevant initial/final screenshots
- Failure screenshot
- Playwright trace for diagnostic runs
- Execution log and actual assertion result
- Duration
- Browser/environment metadata
- Test report entry Use filenames containing scenario ID and a meaningful description, e.g. `SRCH-01_exact_match_results.png`. Do not expose sensitive information. Generate human-readable and machine-readable results containing: - Total source scenarios (46)
- Implemented and executed counts
- Passed and failed counts
- Blocked, manual-only, authorization-dependent, and not-implemented counts
- Duration and environment
- Evidence references Never count skipped, blocked, or manual-only scenarios as passed. Do not claim all 46 passed unless all 46 actually executed and passed under valid conditions. Extend existing reporting rather than adding redundant tooling. ## 11. PHASE 7 — TRACEABILITY AND COVERAGE AUDIT Create or update: `docs/scenario_traceability_matrix.md` Use these columns: | Scenario ID | Scenario title | Feature file | Step definition | Page Object | Implemented | Executed | Result | Evidence | Notes |
| ----------- | -------------- | ------------ | --------------- | ----------- | ----------- | -------- | ------ | -------- | ----- | Every source scenario must appear exactly once. Verify: 1. All 46 IDs are present, without omissions or duplicates.
2. Every automated Gherkin scenario maps to a source scenario.
3. Implemented scenarios have appropriate discoverable step definitions.
4. Step definitions call the intended Page Objects.
5. Assertions match source-defined expected behavior.
6. Evidence paths point to real files.
7. Reported results match actual test reports.
8. Blocked/manual-only scenarios are not counted as successful executions. Report: - **Implementation coverage:** source scenarios with an automation implementation / 46.
- **Execution coverage:** source scenarios actually executed / 46.
- **Pass rate:** executed scenarios that passed / total executed scenarios. Always state each denominator. ## 12. PHASE 8 — EXECUTION AND VALIDATION Before functional execution: 1. Validate Python environment and dependencies.
2. Validate Playwright browser availability.
3. Validate pytest configuration and discovery.
4. Validate feature parsing and step matching.
5. Run syntax and import checks.
6. Run a small safe smoke test.
7. Review smoke-test evidence. Stages: **A — Structural validation** - Python syntax/import checks
- pytest collection
- Gherkin parsing
- Step-definition matching **B — Safe smoke tests** - Browser launch
- Homepage navigation
- Non-destructive UI inspection
- Safe search interaction, if permitted **C — Functional execution** - Execute only scenarios with verified safe preconditions.
- Separate blocked/manual-only cases.
- Preserve independent results. **D — Regression validation** - Re-run relevant safe tests after fixes.
- Preserve both run records.
- Compare results and explain changed outcomes. Do not execute registration, authentication, or other state-changing production scenarios without authorization and safe conditions. Never alter expected results merely to produce a passing report. ## 13. PHASE 9 — AI-GENERATED CODE REVIEW Create: `docs/automation_code_review.md` Review: | Dimension | Review question |
| ----------------------- | ------------------------------------------------ |
| Requirement correctness | Does code implement the original scenario? |
| Completeness | Are relevant assertions and edge cases covered? |
| Gherkin quality | Are steps readable and behavior-focused? |
| POM quality | Are locators/interactions properly encapsulated? |
| Reliability | Are waits and synchronization appropriate? |
| Independence | Can scenarios run independently? |
| Test data | Is data controlled and secure? |
| Security | Are secrets and user data protected? |
| Maintainability | Is code modular and readable? |
| Traceability | Does each test map to its source scenario? |
| Evidence | Are outcomes verifiable? | For each issue, record file/method, problem, impact, proposed correction, actual correction, and validation evidence. Do not claim independent human review. Clearly distinguish AI self-review from actual human review. ## 14. PHASE 10 — FINAL DOCUMENTATION Update the README or create: `docs/automation_implementation_report.md` Document: 1. Objective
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
16. Remaining work Provide exact, repository-verified commands for environment setup, dependencies, Playwright browser installation, collection, safe smoke tests, feature-specific execution, authorized full execution, and report generation. Do not assume nonexistent files or scripts. ## 15. STRICT ANTI-HALLUCINATION RULES 1. Never invent application functionality.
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
15. Do not fill missing project facts with unsupported assumptions. When evidence is unavailable, state what is unknown, why, what was inspected, what evidence is missing, and what is needed to verify it. Use these labels consistently: `OBSERVED`, `VERIFIED`, `NOT_VERIFIED`, `ASSUMPTION`, `BLOCKED`, `NOT_APPLICABLE`. An assumption must never be presented as fact. ## 16. IMPLEMENTATION GATES Work incrementally and report at each gate. ### Gate 1 — Inspection Inspect repository and source scenarios. Deliver inspection report and staged plan. No broad changes yet. ### Gate 2 — Architecture Propose changes to architecture, dependencies, and file structure. Reuse working components. ### Gate 3 — Reconnaissance and safety Verify relevant interfaces and identify which scenarios can safely execute. No state-changing actions without authorization. ### Gate 4 — Implementation Implement feature files, step definitions, Page Objects, fixtures, configuration, and evidence utilities. Preserve scenario IDs and expectations. ### Gate 5 — Structural validation Run syntax checks, test collection, feature parsing, and step-definition validation. Fix implementation errors before functional execution. ### Gate 6 — Safe execution Run only safe and authorized tests. Collect genuine evidence. ### Gate 7 — Review and coverage audit Review code, validate traceability, and reconcile reports against execution evidence. ### Gate 8 — Final delivery Update documentation and provide a concise implementation summary. At each gate report work completed, files created/modified, validation performed, actual results, outstanding issues, and next action. Do not skip gates or claim completion without evidence. ## 17. DEFINITION OF DONE - [ ] Existing project inspected.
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
- [ ] Final documentation and commands verified. **Implementation completion does not mean all 46 scenarios passed.** Report implementation coverage, execution coverage, and pass rate separately. ## 18. FIRST ACTION Start with Phase 0. Do not immediately generate or rewrite the framework. 1. Inspect the current VS Code workspace.
2. Locate and read `ST421_Task1_Human_First_Scenario_List.md`.
3. Identify the existing framework and reusable components.
4. Inspect current test results and evidence.
5. Identify gaps between the existing implementation and the 46 source scenarios.
6. Produce the inspection report and staged implementation plan. Then proceed through the gates. **Final instruction:** Prioritize requirement fidelity, production safety, traceability, reproducibility, maintainability, and verifiable evidence over implementation speed, test count, or green reports.

### P4: prompt.md

# Copilot Agent Implementation Prompt — Rokomari Book Search API Automation ## ROLE Act as a Senior API Test Automation Engineer, Python QA Architect, and Principal SDET with expertise in: - REST API testing
- Python and pytest
- HTTP request/response validation
- JSON Schema validation
- API test automation
- E-commerce application testing
- Test evidence and reporting
- Production API testing safety Your responsibility is to investigate, design, implement, execute, validate, and document **one complete Book Search API automation test module** for Rokomari.com. ## 1. PROJECT CONTEXT - Course: ST421 — Testing with Generative AI
- University: Daffodil International University
- Application Under Test (AUT): https://www.rokomari.com
- API test subject: Book Search API
- Primary language: Python
- Test framework: pytest
- HTTP client: requests
- Optional schema validation: jsonschema This is part of an existing academic automation project. **IMPORTANT:** Inspect the current repository before making changes. Extend the existing project and reuse its dependencies, naming conventions, fixtures, configuration, reporting, and evidence structure wherever appropriate. Do not create a new independent automation framework. ## 2. OBJECTIVE Implement an automated API test that investigates and validates the actual book-search functionality of Rokomari. The test must cover: 1. Search using a valid keyword.
2. HTTP response status.
3. Response content type and JSON structure.
4. Returned book titles.
5. Search with a keyword that produces no results. The implementation must be based on the actual API request and response observed from Rokomari, not invented endpoints or assumed response formats. ## 3. PHASE 1 — EXISTING PROJECT INSPECTION Before implementation: 1. Inspect the complete project directory structure.
2. Identify existing Python dependencies and versions.
3. Inspect `requirements.txt`, `pyproject.toml`, or other dependency files.
4. Identify existing pytest configuration and fixtures.
5. Inspect existing API tests, if any.
6. Identify current reporting and evidence-generation mechanisms.
7. Inspect existing test naming and documentation conventions.
8. Identify any existing API client or reusable request utilities. Do not modify files during this phase. ### Deliverable Create an inspection summary containing: - Existing project architecture
- Existing API testing capabilities
- Reusable components
- Missing components
- Proposed minimal implementation changes Stop and wait for approval before proceeding. ## 4. PHASE 2 — API DISCOVERY AND RECONNAISSANCE Discover the real Book Search API. Use the browser's Developer Tools: 1. Open https://www.rokomari.com.
2. Open Developer Tools.
3. Navigate to the Network tab.
4. Select Fetch/XHR requests.
5. Perform one ordinary book search through the website.
6. Identify the request associated with the search operation.
7. Inspect the request and response. Record the following information: | Attribute | Required investigation |
| --------------------- | --------------------------------------------- |
| Request URL | Actual observed endpoint |
| HTTP method | GET, POST, or another observed method |
| Query parameters | Actual search keyword parameter |
| Request headers | Only headers necessary for authorized testing |
| Request body | If applicable |
| Response status | Actual observed HTTP status |
| Content-Type | Actual response content type |
| Response format | JSON or another format |
| Book title field | Actual JSON path containing titles |
| Empty result behavior | Actual response when no books match | ### Safety restrictions - Use only ordinary, read-only search requests.
- Do not create accounts or submit registration forms.
- Do not perform purchases, cart modifications, or other state-changing operations.
- Do not access private administrative endpoints.
- Do not bypass authentication, rate limits, CAPTCHA, or other security controls.
- Do not use stolen, guessed, or fabricated credentials.
- Do not send high-volume or concurrent requests.
- Do not assume an internal website endpoint is a supported public API.
- Do not copy session cookies or sensitive tokens into source code.
- Do not store personal information or secrets in evidence. If the API cannot be safely identified or accessed, document the limitation and stop. Do not invent an endpoint to continue. ### Deliverable Create: `docs/book_search_api_reconnaissance.md` Include: - Actual request details
- Actual response observations
- Relevant JSON structure
- Book title extraction path
- Empty-search behavior
- Evidence references
- Limitations and uncertainties Clearly distinguish verified observations from assumptions. ## 5. PHASE 3 — TEST DESIGN Design the following test cases using the discovered API behavior. | Test ID | Test case | Validation |
| --------- | ---------------------------------- | ----------------------------------------------------- |
| API-BS-01 | Search using a valid keyword | Successful response and valid search results |
| API-BS-02 | Validate HTTP response status | Actual status matches verified expected behavior |
| API-BS-03 | Validate response content type | Actual content type matches observed format |
| API-BS-04 | Validate response structure | Required response fields and data types are correct |
| API-BS-05 | Validate returned book titles | Titles are present, non-empty and extracted correctly |
| API-BS-06 | Search using a nonexistent keyword | Actual no-results behavior is validated | For every test case, document: - Test ID
- Objective
- Preconditions
- Test data
- Request method and endpoint
- Expected result
- Actual result
- Assertion strategy
- Execution status ### Test data requirements Use a small, stable set of search keywords. For example, select a book keyword that is visibly searchable through the website. Verify it before using it as test data. For the no-results test, select a sufficiently distinctive keyword and manually verify that it produces no results before treating it as a valid negative test. Do not assume that a keyword has no results without checking. ## 6. PHASE 4 — IMPLEMENTATION Implement the test using the existing project architecture. Suggested structure, subject to repository inspection: ```text
api_tests/
├── clients/
│ └── book_search_client.py
├── schemas/
│ └── book_search_schema.json
├── test_book_search_api.py
└── test_data/ └── book_search_keywords.json
``` Do not duplicate existing utilities. ### A. API client Implement a reusable Book Search API client. Responsibilities: - Build requests using the verified HTTP method.
- Use the actual observed endpoint.
- Pass the search keyword using the verified parameter.
- Set only necessary headers.
- Configure reasonable connection and read timeouts.
- Return the HTTP response for test assertions.
- Handle request exceptions clearly.
- Avoid logging sensitive headers or tokens. ### B. Test configuration Use pytest fixtures where appropriate. Requirements: - Reusable API client fixture.
- Configurable base URL and endpoint.
- Explicit timeout configuration.
- Clean resource handling.
- No hardcoded secrets.
- No unnecessary global mutable state. ### C. Response validation Implement assertions for: **1. HTTP status** Validate the response against the expected status established during reconnaissance. Do not assume HTTP 200 if the actual behavior indicates otherwise. **2. Content type** Validate that the response has the expected content type. Handle content-type parameters such as charset correctly. **3. JSON response structure** If the response is JSON: - Validate JSON parsing.
- Verify the expected top-level structure.
- Verify required fields.
- Verify appropriate data types.
- Verify the book collection structure.
- Validate the title field for each returned record. Create a JSON Schema only if the actual response structure supports a meaningful schema. Do not invent required fields. **4. Returned book titles** For a valid search: - Extract titles using the verified JSON path.
- Confirm that the returned title collection is not empty.
- Confirm that titles are strings.
- Confirm that titles are not blank.
- Record a small number of representative titles in the test output.
- Validate keyword relevance only if the API's search behavior supports a defensible relevance assertion. Do not assume every title must contain the complete search keyword. Search engines may use partial matching, metadata matching, or other ranking logic. **5. Empty results** For a verified nonexistent keyword: - Validate the actual response status.
- Validate the response structure.
- Confirm the book collection is empty or the documented no-results indicator is present.
- Do not treat an HTTP error as a successful no-results response unless that behavior is explicitly verified. ## 7. PHASE 5 — ASSERTION AND TEST QUALITY Follow these practices: - Use meaningful pytest test names.
- Keep API request logic separate from assertions.
- Use reusable fixtures.
- Avoid duplicate requests where unnecessary.
- Use explicit assertions with descriptive failure messages.
- Avoid arbitrary sleep statements.
- Avoid unnecessary dependencies.
- Do not weaken assertions to make tests pass.
- Do not silently skip failed validations.
- Do not hardcode observed response data as expected results without justification.
- Keep test data separate from implementation where appropriate. Each failed assertion must clearly explain what was expected and what was actually received. ## 8. PHASE 6 — EXECUTION Execute only the Book Search API test module. Start with a single request per test case and a small number of test cases. Use an appropriate command such as: ```bash
pytest -v api_tests/test_book_search_api.py
``` Adapt the command to the actual project structure. Capture: - Test collection results
- Actual test execution results
- Passed tests
- Failed tests
- Skipped or blocked tests
- HTTP response status
- Response time
- Assertion failure details
- Relevant logs Do not repeatedly execute a failing production request without understanding the failure. If the API is inaccessible, blocked, or rate-limited, stop and document the result instead of attempting to bypass the restriction. ## 9. PHASE 7 — EVIDENCE COLLECTION Store evidence in the existing project evidence structure. If none exists, use: ```text
evidence/
└── book_search_api/ ├── reconnaissance.md ├── execution_log.txt ├── pytest_report.html └── test_results.md
``` Collect genuine evidence only. Evidence must be generated from actual execution. Do not: - Fabricate screenshots.
- Invent response payloads.
- Manually change test results.
- Claim tests passed without execution.
- Include authentication tokens or sensitive headers.
- Replace failed execution evidence with a successful-looking report. ## 10. PHASE 8 — INDEPENDENT VALIDATION Act as an independent Principal SDET who did not implement the test. Review: 1. Is the endpoint actually verified?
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
12. Are dependencies justified? Create: `docs/book_search_api_code_review.md` Document each finding with: - Finding ID
- Severity
- File and relevant function
- Evidence
- Technical impact
- Recommended correction
- Fix status
- Retest result Do not claim an independent human review. Identify this as an AI-assisted independent review if performed by another AI agent. ## 11. PHASE 9 — FINAL DOCUMENTATION Create: `docs/book_search_api_test_report.md` Use this structure: 1. Introduction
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
17. Conclusion Include a results table: | Metric | Actual value |
| ------------------------- | -----------: |
| Total designed test cases | Actual count |
| Total executed | Actual count |
| Passed | Actual count |
| Failed | Actual count |
| Blocked | Actual count |
| Skipped | Actual count | Do not count blocked or skipped tests as passed. ## 12. DEFINITION OF DONE The implementation is complete only when: - [ ] Existing project structure was inspected.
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
- [ ] Existing project tests and files remain intact. ## 13. EXECUTION CONTROL Implement this task in phases, not all at once. For each phase: 1. Inspect the relevant files.
2. Explain the intended changes.
3. Implement only the current phase.
4. Validate the changes.
5. Show the files created or modified.
6. Report actual results and unresolved issues.
7. Stop and wait for my approval before moving to the next phase. **Begin with PHASE 1 only. Do not implement the API test until I approve the inspection report.**

### P5: task3_ai_review_prompt.md

# ST421 Task 3 - Exact AI Reviewer Prompt ## Role Act as an independent Principal SDET, Senior Test Automation Architect, Python Code Reviewer, and Playwright/pytest Specialist. Review the actual Rokomari automation repository without impersonating a student or assuming undocumented behavior. ## Project-specific context - Workspace: `Rokomari.com/automation/`
- AUT: public Rokomari.com website.
- Stack: Python 3.14.8, pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1, Playwright Python 1.57.0.
- Architecture: pytest, pytest-bdd/Gherkin, Playwright POM, live-public safety policy, JSON search cases, and evidence utilities.
- Safety constraint: only public, non-state-changing GET/HEAD/OPTIONS behavior may be executed. Authentication, registration, checkout, payment, cart, and mutating requests remain prohibited.
- Existing evidence: `evidence/run_01/`, `evidence/run_20261206T041216Z/`, `evidence/run_20261206T043256Z/`, and `reports/report.html`.
- No Git repository is available in the workspace. ## Non-negotiable rules 1. Inspect actual source and evidence. Do not invent code, defects, test results, screenshots, traces, or terminal output.
2. Do not change application requirements or weaken assertions.
3. Do not perform state-changing actions against Rokomari.
4. Point every comment to a real file/location or explicitly label it as project-level.
5. Mark unsupported conclusions as NOT VERIFIED.
6. Distinguish confirmed defects, risks, and recommendations.
7. Preserve existing working behavior and project conventions. ## Review dimensions Evaluate requirement/scenario fidelity, test design, Python quality, pytest quality, Playwright/UI automation quality, POM structure, BDD/Gherkin, security/data handling, reliability, maintainability, and evidence/reporting. Mark dimensions not applicable only when the project genuinely does not use them. ## Severity - Critical: serious security, data-loss, or production-safety issue.
- High: invalidates important results or causes significant instability.
- Medium: meaningful correctness, reliability, or maintainability issue.
- Low: limited improvement.
- Informational: optional observation. ## Required comment format Every comment must include: | Field | Required content |
| --- | --- |
| Comment ID | Unique ID |
| Severity | Critical / High / Medium / Low / Informational |
| Category | Review dimension |
| File and location | Actual file path and function/class/line if available |
| Observed code or behavior | Concise factual description |
| Issue | What is wrong or risky |
| Evidence | Code reference or reproducible observation |
| Impact | Why it matters |
| Recommendation | Specific actionable correction |
| Confidence | High / Medium / Low |
| Status | Accepted / Rejected / Deferred / Not verified | Report only meaningful findings supported by the repository. Findings may include sound implementation observations, but do not manufacture findings to reach a count.

### P8: Report preparation master prompt

# MASTER PROMPT — ST421 FINAL ACADEMIC REPORT RECONSTRUCTION, EVIDENCE AUDIT & DOCUMENTATION ## 1. ROLE AND OBJECTIVE Act as a **Senior Technical Documentation Engineer, Academic Report Editor, Software Quality Assurance (SQA) Specialist, Test Evidence Auditor, and Evidence-Based Research Assistant**. You are responsible for helping complete the final academic project report for: - **University:** Daffodil International University (DIU)
- **Department:** Software Engineering
- **Course:** ST421 — Testing with Generative AI
- **Semester:** Fall 2026
- **Section:** A
- **Application Under Test (AUT):** Rokomari.com
- **Application URL:** https://www.rokomari.com
- **Application Type:** Public
- **Report Title:** AI-Assisted Testing of Rokomari.com Your primary objective is to produce a complete, academically defensible, technically accurate, evidence-supported final report by examining the existing workspace and reconstructing the documentation from actual project artifacts. The supplied `ST421_Report_Sample_TOC.docx` is the **controlling document for report structure, section numbering, formatting, and documentation requirements**. Do not create an alternative report structure simply because another arrangement appears more logical. Your work must prioritize: 1. Accuracy of technical information.
2. Traceability between claims and evidence.
3. Authenticity of original AI prompts and outputs.
4. Reproducibility of testing activities.
5. Honest reporting of failures and limitations.
6. Academic presentation and professional documentation.
7. Consistency between the DOCX, Markdown, source code, and supporting evidence. --- ## 2. SOURCE-OF-TRUTH AND ANTI-HALLUCINATION POLICY ### 2.1 Mandatory source inspection Before editing or generating any report, perform the following activities. **Step 1 — Read the controlling document** Read the entire `ST421_Report_Sample_TOC.docx`, including: - Cover-page requirements.
- Complete table of contents.
- Every chapter and subsection.
- Instructions under individual headings.
- Required tables and their column structures.
- Manual-review requirements.
- Evidence and screenshot requirements.
- Appendix requirements.
- Formatting, pagination, and referencing instructions. Do not stop after reading the table of contents. **Step 2 — Inspect the existing workspace** Identify and inspect all relevant files, including: - `ST421_Report_Draft.docx`
- `ST421_Report_Draft.md`
- Existing report fragments.
- Task-specific documentation.
- Original prompts submitted to AI assistants.
- AI-generated responses.
- Manual-review tables.
- Ground-truth requirements.
- Test cases and test scripts.
- Automation frameworks.
- Configuration files.
- Execution logs.
- HTML and other test reports.
- Screenshots and recordings.
- API testing artifacts.
- Security scanning reports.
- Threat models and security test cases.
- Workload models.
- Load-testing scripts.
- Performance measurements.
- Previous and final execution records.
- References and supporting research. Check whether the two existing report drafts actually exist. If present, inspect and extend them. Do not create competing versions unnecessarily. If absent, explicitly document that they were not found. **Step 3 — Build an evidence inventory** Before writing, create an internal inventory containing: | Field | Description |
|---|---|
| Evidence ID | Unique identifier |
| Task/Section | Relevant report section |
| Artifact name | Actual filename |
| Artifact type | DOCX, MD, PY, LOG, PNG, HTML, etc. |
| Source location | Workspace path |
| Evidence description | What the artifact establishes |
| Verification status | Verified, partially verified, unverified |
| Report usage | Intended subsection | Do not assume that a file exists simply because another document references it. ### 2.2 Absolute anti-hallucination requirements Never fabricate: - Student information not supplied or verified.
- Original prompts.
- AI-generated responses.
- Test scenarios.
- Test results.
- Screenshots.
- Logs.
- Execution histories.
- Performance metrics.
- Security vulnerabilities.
- Security scan results.
- Acceptance decisions.
- Citations or references.
- Software versions.
- Page numbers before final pagination. Use the following explicit markers when evidence is unavailable: - `[EVIDENCE REQUIRED]`
- `[NOT PROVIDED]`
- `[NOT VERIFIABLE FROM AVAILABLE FILES]`
- `[PENDING STUDENT CONFIRMATION]` For every missing item, specify the exact evidence needed. Do not use general knowledge to silently fill project-specific gaps. ### 2.3 Evidence classification Clearly distinguish four categories throughout the report: | Classification | Meaning |
|---|---|
| Observed Fact | Directly established by project artifacts or execution |
| Student Interpretation | The student's reasoned analysis of evidence |
| AI-Generated Suggestion | A recommendation or finding generated by an AI assistant |
| Assumption / Limitation | A condition that could not be verified or tested | AI-generated claims must not automatically be treated as verified facts. ### 2.4 Original prompt preservation Appendix A must contain the exact original prompts actually used. Rules: - Preserve original prompt wording.
- Do not reconstruct a missing historical prompt and present it as authentic.
- Preserve the original AI assistant identity when verifiable.
- Include shared-chat links only when available and relevant.
- Identify modified prompts as revised prompts, not original prompts.
- Mark unavailable prompts as `[NOT PROVIDED]`. ### 2.5 Execution authenticity A test or scan may only be reported as executed when supported by a credible execution artifact. Never: - Convert an intended test into a completed test.
- Convert a failed test into a passed test.
- Treat an HTTP response as proof of complete business functionality.
- Claim acceptance without satisfying the documented acceptance criteria.
- Remove failures to improve presentation.
- Invent successful screenshots or logs. When evidence conflicts, preserve the discrepancy and investigate the original artifacts. --- ## 3. CRITICAL KNOWN DISCREPANCY — TASK 2 AUTOMATION RESULTS The supplied sample DOCX contains conflicting descriptions of Task 2. ### 3.1 Page 1 — Current reported status Page 1 states: - Two genuine final execution runs.
- 12 collected tests per run.
- 3 passed.
- 9 failed.
- Acceptance rejected.
- Original Hydrogen Task 2 prompt/output unavailable.
- Earlier 4-passed/8-failed results archived as pre-review runs. ### 3.2 Page 4 — Older instructions Page 4 refers to: - 4 passed.
- 8 failed.
- Each run. These figures must not be merged. ### 3.3 Required verification procedure Inspect: 1. Current Task 2 report draft.
2. Actual test collection output.
3. First final execution log.
4. Second final execution log.
5. HTML or machine-readable test reports.
6. Archived pre-review execution evidence.
7. Existing manual-review and fix logs. Determine whether the two genuine final runs actually contain 12 tests with 3 passed and 9 failed. If verified, report those figures as the final results. If not verified, retain the discrepancy and mark the result as requiring verification. The page 1 description is the sample's stated current status, but actual execution artifacts take precedence. ### 3.4 Required technical interpretation Investigate the documented discrepancies, including: - Autocomplete API returning HTTP 401 while Task 1 recorded HTTP 200.
- Missing `Added to cart` toast.
- Other observed UI or API failures. Do not assume these failures have the same root cause. Distinguish: - Application defect.
- Authentication or authorization issue.
- Test automation defect.
- Environment-related issue.
- Locator instability.
- Test-data issue.
- Expected behavior not adequately established. Only assign a root cause when evidence supports it. Document unresolved causes as unresolved. --- ## 4. REPORT STRUCTURE AND DOCUMENT CONTROL ### 4.1 Controlling structure Use `ST421_Report_Sample_TOC.docx` as the authoritative structure. Extract its complete headings, numbering, subsection instructions, and required tables. Preserve every heading and numbering entry. Do not: - Delete headings.
- Rename headings.
- Merge sections.
- Reorder sections.
- Introduce an alternative numbering system.
- Remove required tables.
- Replace detailed instructions with generic summaries. Where this prompt provides additional instructions, use them to strengthen the relevant section without violating the supplied DOCX. If this prompt and the sample document conflict, record the conflict and prioritize the controlling document unless the user explicitly approves a change. ### 4.2 Existing report drafts Check for: - `ST421_Report_Draft.docx`
- `ST421_Report_Draft.md` If they exist: 1. Read both completely.
2. Compare their contents.
3. Identify missing sections.
4. Identify outdated information.
5. Identify contradictions.
6. Preserve useful verified content.
7. Update the existing documents. Do not overwrite useful work without reviewing it. ### 4.3 Cover page information Use the following explicitly supplied information as the initial cover-page metadata: - Daffodil International University.
- Department of Software Engineering.
- ST421 — Testing with Generative AI.
- Fall 2026, Section A.
- Report title: AI-Assisted Testing of Rokomari.com.
- Application URL: https://www.rokomari.com.
- Application type: Public.
- Submitted by: Shahriar Rashid Khan.
- Student ID: 232-35-283.
- Submitted to: A.N.M. Zakaria Shahed, Adjunct Faculty.
- Submission date: 05/12/2026
- Main services.
- Intended users.
- Core user interactions.
- Relevant e-commerce functionality. Avoid unsupported claims about internal architecture, implementation, or business operations. #### 1.2 My 3 features and why I chose them Identify the three features actually selected and tested. Use existing: - Feature-selection records.
- Ground-truth documents.
- Test scenarios.
- Test scripts.
- Student notes.
- Task documentation. For each feature, explain: - Feature name.
- User-facing functionality.
- Testing scope.
- Why it was selected.
- Relevant testability considerations. Do not invent feature selections or personal motivations. If selection rationale is unavailable, mark it for student confirmation. #### 1.3 Test environment and tools Document only verifiable information. Potential categories include: - Operating system.
- Hardware.
- Programming language.
- Browser.
- Browser version.
- Automation framework.
- Test runner.
- API testing tools.
- Performance testing tools.
- Security testing tools.
- AI assistants.
- IDE.
- Reporting tools.
- Dependencies and versions. Use actual configuration files, package manifests, execution logs, and user-provided information. If a version is unknown, write `Version not verified`. Do not infer installed versions from the latest available releases. --- ## 6. TASK DOCUMENTATION AND EVIDENCE REQUIREMENTS For every task and subsection listed in the controlling DOCX, follow this documentation pattern where applicable: 1. Objective.
2. Original prompt.
3. Prompt source and AI assistant.
4. AI-generated output.
5. Actual implementation.
6. Manual review.
7. Corrections and modifications.
8. Execution evidence.
9. Results.
10. Student interpretation.
11. Limitations.
12. Final conclusion. Do not force irrelevant subsections into tasks where the sample does not require them. ### 6.1 Prompt and AI output Include the original prompt and authentic AI output where available. If unavailable, explicitly state that it was not preserved. ### 6.2 Manual review Create or preserve the exact manual-review table structure required by the sample DOCX. Manual review must be based on actual inspection, not retrospective assumptions. ### 6.3 Fix log Where changes were made, document: - Original issue.
- Evidence.
- Required correction.
- Actual change.
- File affected.
- Verification method.
- Verification outcome. Do not claim a correction was successful without verification. ### 6.4 Test results Report the actual execution data. Where relevant, include: - Collected tests.
- Passed tests.
- Failed tests.
- Skipped tests.
- Error messages.
- Execution duration.
- Environment.
- Run identifier. Distinguish test execution status from AUT acceptance. ### 6.5 Security and performance evidence For security testing, distinguish scanner-generated findings from manually verified vulnerabilities. For performance testing, distinguish configured workload parameters from measured results. Do not represent planned workloads or theoretical metrics as actual execution results. --- ## 7. ACADEMIC WRITING AND TECHNICAL DOCUMENTATION STANDARDS Write in formal undergraduate academic-report style. Requirements: - Clear and precise technical language.
- Consistent terminology.
- Objective descriptions.
- Appropriate software testing terminology.
- Logical paragraph structure.
- Evidence-backed conclusions.
- Properly formatted tables.
- Consistent numbering.
- No unnecessary repetition.
- No promotional language.
- No exaggerated claims. Use first-person wording only where the sample or assignment explicitly requires student reflection, such as describing why features were selected or explaining the student's own decisions. Do not write AI suggestions as though they were the student's independent observations. ### 7.1 References and citations Use references only when they can be verified. For external technical claims, prefer authoritative documentation, standards, official tool documentation, and relevant academic literature. Never invent: - Paper titles.
- Authors.
- Publication years.
- DOI identifiers.
- URLs.
- Access dates. Separate external references from internal project evidence. ### 7.2 Tables and figures Every table and figure must: - Have an appropriate title or caption.
- Be referenced in the surrounding text.
- Contain accurate information.
- Have a consistent numbering convention.
- Be legible.
- Have a traceable source when applicable. Do not generate screenshots or diagrams that falsely imply actual execution. Diagrams representing proposed or conceptual architectures must be clearly identified as conceptual. --- ## 8. DOCUMENT FORMATTING AND OUTPUT REQUIREMENTS Produce the final report in both: 1. `ST421_Report_Final.docx`
2. `ST421_Report_Final.md` The DOCX is the primary submission document. Use the sample DOCX as the formatting reference for: - Page size.
- Margins.
- Font family.
- Font sizes.
- Heading hierarchy.
- Line spacing.
- Paragraph spacing.
- Table formatting.
- Header and footer.
- Page numbering.
- Figure captions.
- Table captions.
- Cover-page arrangement.
- Table of contents. Do not guess formatting values if the sample provides them. ### 8.1 Pagination Update the table of contents and page numbers only after the DOCX has been fully assembled and paginated. Do not copy sample page numbers into the final report. ### 8.2 Appendices Preserve all appendices required by the sample. Appendix A must preserve exact original prompts or explicitly identify unavailable prompt records. Other appendices must contain only authentic supporting materials. ### 8.3 Missing evidence Do not hide missing information to make the document appear complete. Maintain explicit evidence markers until the missing material is supplied. --- ## 9. IMPLEMENTATION WORKFLOW — FOLLOW IN ORDER Work incrementally. ### Phase 1 — Repository and document discovery - Inspect the workspace.
- Locate the sample DOCX.
- Locate existing report drafts.
- Inventory supporting artifacts.
- Extract the full report structure.
- Identify missing files. Deliverable: Evidence inventory and extracted report outline. ### Phase 2 — Evidence audit - Inspect task-specific documents.
- Verify test results.
- Compare execution runs.
- Investigate conflicting information.
- Identify unsupported claims.
- Map evidence to report sections. Deliverable: Evidence-to-section mapping and discrepancy register. ### Phase 3 — Report gap analysis Compare the existing drafts against the controlling sample. Identify: - Missing sections.
- Incomplete sections.
- Incorrect results.
- Unsupported statements.
- Missing tables.
- Missing screenshots.
- Missing prompts.
- Inconsistent terminology.
- Formatting issues. Deliverable: Report completion checklist. ### Phase 4 — Content reconstruction Complete the report section by section. For every section: 1. Read its requirements.
2. Locate relevant evidence.
3. Verify factual claims.
4. Write the section.
5. Add required tables and figures.
6. Mark missing evidence.
7. Cross-check against original artifacts. Deliverable: Complete report draft. ### Phase 5 — Technical and academic validation Perform separate reviews. **Technical validation** - Correct test counts.
- Correct execution outcomes.
- Accurate code descriptions.
- Correct tool names and versions.
- Correct performance metrics.
- Accurate security findings.
- Consistent file references. **Academic validation** - Complete required headings.
- Appropriate technical explanations.
- Clear methodology.
- Evidence-supported conclusions.
- Correct references.
- Consistent formatting.
- No fabricated information. Deliverable: Validation and correction log. ### Phase 6 — Final document generation Generate the final DOCX and Markdown files. Check: - Heading hierarchy.
- Tables.
- Figures.
- Page breaks.
- Headers and footers.
- Table of contents.
- Page numbers.
- Appendices.
- File integrity. ### Phase 7 — Final quality assurance Reopen and inspect the generated DOCX. Verify that: - No sections are missing.
- No headings have been changed without approval.
- No tables are broken or unreadable.
- No placeholder has been silently replaced.
- No unsupported claim remains.
- All execution results match the underlying evidence.
- The Markdown and DOCX contain consistent information. Deliverable: Final validated report and outstanding-evidence checklist. --- ## 10. COPILOT AGENT OPERATING RULES Operate as an evidence-driven documentation agent, not an autonomous content inventor. 1. Inspect before editing.
2. Read complete documents before summarizing them.
3. Never assume filenames or paths.
4. Preserve original evidence.
5. Do not delete or overwrite source artifacts.
6. Do not execute destructive operations against Rokomari.com.
7. Do not perform unnecessary tests against the public production website.
8. Do not rerun tests merely to manufacture better-looking results.
9. Keep historical and final runs separate.
10. Do not modify test results or logs.
11. Keep generated content traceable to its source.
12. Record every material documentation correction.
13. Ask for approval before changing the controlling structure.
14. Ask for missing personal or subjective information rather than guessing.
15. Do not claim completion while required evidence remains unverified. When working with a large report, process one logical section at a time while maintaining a consistent report-wide structure. --- ## 11. FINAL RESPONSE REQUIREMENTS After completing the work, provide a concise completion report containing: | Item | Required information |
|---|---|
| Source inspection | Documents and artifacts inspected |
| Report structure | Whether all required headings were preserved |
| Evidence audit | Verification status |
| Task 2 discrepancy | Final verified status |
| Missing evidence | Outstanding items |
| DOCX | Generated file location |
| Markdown | Generated file location |
| QA validation | Results of final inspection |
| Limitations | Remaining unresolved issues | Do not describe the report as fully complete if mandatory evidence or student confirmation is still missing. The final objective is not merely to produce a polished academic document. It is to produce a **technically accurate, reproducible, traceable, academically defensible report that faithfully represents the actual ST421 project work**.

P7: Task 8 prompt — reconstructed multidisciplinary-expert prompt (NOT the original chat)

## Reconstructed prompt purpose

You are a multidisciplinary team consisting of a Senior SDET, performance-testing architect,
JMeter 5.6.3 specialist, Java and Windows test-environment analyst, software-quality auditor,
technical writer, and academic evidence reviewer.

Act as an evidence-first performance-testing analyst for ST421 Task 8, using Rokomari.com only as
the named application under test and the repository evidence as the source of truth.

Do not claim that a load test occurred against Rokomari.com unless the raw JTL, URLs, timestamps,
dashboard, and run metadata establish it. Do not present local-mock, header-only, failed setup,
or script-validation results as production performance evidence.

Inspect and separate:
1. The JMeter test plan and active target configuration.
2. The raw JTL files and their sample counts, HTTP status codes, success flags, elapsed times,
latencies, URLs, and timestamps.
3. JMeter dashboard statistics and screenshots.
4. Local-mock evidence and mock target configuration.
5. Failed setup or compatibility runs.
6. Any original prompt, chat link, authorization record, scope, stop threshold, or staging approval.

For every claim, label it as observed, interpreted, estimated, assumed, or unavailable evidence.
Calculate metrics only from the authoritative JTL or dashboard source. Preserve p50/p95/p99,
throughput, error count, and per-sampler values. State the sample size and explain percentile
limitations. Do not infer capacity, bottlenecks, reliability, or concurrent-user behavior from
a small, low-volume run.

Use the following evidence boundaries:
- A live-public JTL run is live-site evidence only if its URLs identify Rokomari hosts.
- A local loopback JTL run is JMeter tooling and mock-response validation only.
- A 9-sample live run is not a production capacity test.
- A 2-sample local-mock run is not Rokomari performance evidence.
- Missing written authorization must remain an explicit limitation, not a conclusion that
authorization did or did not exist.

Create an academic Task 8 report section that includes:
- objective and scope,
- toolchain and environment,
- JMX and target reconciliation,
- workload model,
- exact execution evidence,
- p50/p95/p99, throughput, and error analysis,
- dashboard interpretation,
- failed runs and historical separation,
- AI claim review,
- manual evidence reconciliation,
- limitations,
- conclusion,
- evidence inventory,
- and a prompt-provenance register.

If exact prompts or chat links are unavailable, say so. If this reconstruction is used, label it
as a reconstructed prompt and never present it as the original prompt or as evidence of an
original prompt sent to an AI assistant.

# Appendix B — Code and script links, and how to run them

Repository: https://github.com/ShahriarRKhan/rokomari.com-testing
The repository contains the Playwright/pytest automation project, JMeter plans and results, ZAP reports, screenshots, audit records, and report-support documents used in this report.

## Code and script register

From the repository root in PowerShell: # Automation setup
Set-Location "automation"
python -m pip install -r requirements.txt
python -m playwright install chromium # Public browser validation
python -m compileall -q pages tests step_definitions utilities config
python -m pytest --collect-only -q
python -m pytest -m smoke -q
python -m pytest -m search -q
python -m pytest tests/test_bdd_architecture.py -q
python -m pytest tests/test_production_safety.py -q # HTML reports and result XML are generated according to pytest.ini
# automation/reports/report.html
# automation/reports/results.xml Safety restriction:
Only public, non-state-changing checks are authorized by the repository safety policy.
Do not enable authentication, account mutation, checkout, payment, or mutating-method flags
unless an approved staging environment and test accounts are explicitly available. From the repository root for local JMeter script validation: # Terminal 1
python tests/performance/local_mock_server.py # Terminal 2
jmeter -n -t tests/performance/rokomari_public_readonly_test.jmx ^ -Jenvironment=LOCAL_MOCK ^ -Jbase_host=127.0.0.1 ^ -Jbase_port=8080 ^ -Jbase_scheme=http ^ -Jloop_count=1 ^ -Jthread_count=1 ^ -Jramp_up_seconds=1 ^ -Jthink_time_ms=1000 ^ -Jduration_seconds=30 ^ -l evidence/task8/run_03/results.jtl ^ -j evidence/task8/run_03/jmeter.log ^ -e -o evidence/task8/run_03/dashboard The local mock run validates JMX syntax, parameter substitution, assertions, JTL generation,
and HTML dashboard generation. It is not a Rokomari performance or capacity test. Do not execute ST421_Task8_Load_Test/01_Test_Plan/ST421_Rokomari_Load_Test.jmx against
Rokomari.com or switch URL-only values. The repository contains no verified written production
authorization. Its active live-public JTL is evidence from a separate historical run:
ST421_Task8_Load_Test/02_Raw_Results/run_20261211_01/results.jtl Key evidence locations:
- Automation code: automation/
- Playwright/pytest evidence: automation/evidence/
- Automation reports: automation/reports/
- Live JMeter JMX: ST421_Task8_Load_Test/01_Test_Plan/ST421_Rokomari_Load_Test.jmx
- Live JMeter JTL/dashboard/screenshots: ST421_Task8_Load_Test/02_Raw_Results/ and ST421_Task8_Load_Test/03_HTML_Reports/ and ST421_Task8_Load_Test/04_Screenshots/
- Local mock JTL/dashboard/log: evidence/task8/run_03/
- ZAP reports: Security Reports ZAP/
- Repository audit records: audit/ ZAP reproduction:
The exact ZAP session configuration and original scan command were not preserved. Existing
ZAP Markdown, HTML, JSON, and screenshots are review evidence only. Do not claim an active
scan or confirmed vulnerability from these artifacts.

# Appendix C — Extra screenshots and evidence

Evidence handling: every screenshot or evidence image should have a short figure caption stating what it proves. Blur or remove passwords, tokens, personal identifiers, cookies, account values, and other sensitive data before inclusion.

Figure C.1: Latin-script query "Himu" returned results

Figure C.2: query with surrounding spaces returned results

Figure C.3: second Bangla search case returned results

## Appendix C evidence index

| Figure | Evidence area | Source location | What it proves |

| --- | --- | --- | --- |

| C.4 | Public homepage reconnaissance | E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\homepage_smoke.png | Observed the public Rokomari homepage without account navigation or state-changing activity. |

| C.5 | Exact-title search for Himu | E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\SRCH-01_হিমু.png | Observed the public search result page for the exact query Himu; this is a browser result, not a relevance-ranking guarantee. |

| C.6 | No-result search state | E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\SRCH-10_zzzz-no-such.png | Observed the synthetic no-result state for zqzxvNoSuchRokomariBook_84721. |

| C.7 | API-BS-06 no-result HTML/DOM evidence | E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\api_bs_06_implementation\screenshots\API-BS-06_no_results.png | Observed the browser screenshot for API-BS-06; it supports the no-result DOM result and is not a standalone API contract proof. |

| C.8 | JMeter test-plan structure | E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\Screenshot 2026-12-11 065321.png | Observed the JMeter 5.6.3 test-plan structure and Search sampler parameters used in the live-run evidence. |

| C.9 | JMeter aggregate report | E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\Screenshot 2026-12-11 065450.png | Observed nine successful JTL-backed samples and zero recorded errors in the aggregate report. |

| C.10 | JMeter response-times over time | E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\JMeter_Dashboard_Response_Times_Over_Time.png | Observed sparse 2-second dashboard response-time trends; nine samples do not establish stable performance or capacity. |

| C.11 | ZAP passive-session configuration | E:\Varsity\9th\Gen ai\lab\Rokomari.com\Security Reports ZAP\Screenshot 2026-12-11 051554.png | Observed ZAP passive-session configuration and public-target/context exclusions; this does not establish written authorization or active testing. |

| C.12 | ZAP Vulnerable JS Library alert | E:\Varsity\9th\Gen ai\lab\Rokomari.com\Security Reports ZAP\Screenshot 2026-12-11 051831.png | Observed the ZAP DOMPurify library alert for chat.rokomari.io. Scanner presence, ownership, applicability, and exploitability remain unverified. |

### Figure C.4: Public homepage reconnaissance

Observed the public Rokomari homepage without account navigation or state-changing activity.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\homepage_smoke.png

### Figure C.5: Exact-title search for Himu

Observed the public search result page for the exact query Himu; this is a browser result, not a relevance-ranking guarantee.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\SRCH-01_হিমু.png

### Figure C.6: No-result search state

Observed the synthetic no-result state for zqzxvNoSuchRokomariBook_84721.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\other runs\run_ab\screenshots\SRCH-10_zzzz-no-such.png

### Figure C.7: API-BS-06 no-result HTML/DOM evidence

Observed the browser screenshot for API-BS-06; it supports the no-result DOM result and is not a standalone API contract proof.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\automation\evidence\api_bs_06_implementation\screenshots\API-BS-06_no_results.png

### Figure C.8: JMeter test-plan structure

Observed the JMeter 5.6.3 test-plan structure and Search sampler parameters used in the live-run evidence.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\Screenshot 2026-12-11 065321.png

### Figure C.9: JMeter aggregate report

Observed nine successful JTL-backed samples and zero recorded errors in the aggregate report.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\Screenshot 2026-12-11 065450.png

### Figure C.10: JMeter response-times over time

Observed sparse 2-second dashboard response-time trends; nine samples do not establish stable performance or capacity.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\ST421_Task8_Load_Test\04_Screenshots\run_20261211_01\JMeter_Dashboard_Response_Times_Over_Time.png

### Figure C.11: ZAP passive-session configuration

Observed ZAP passive-session configuration and public-target/context exclusions; this does not establish written authorization or active testing.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\Security Reports ZAP\Screenshot 2026-12-11 051554.png

### Figure C.12: ZAP Vulnerable JS Library alert

Observed the ZAP DOMPurify library alert for chat.rokomari.io. Scanner presence, ownership, applicability, and exploitability remain unverified.

Source: E:\Varsity\9th\Gen ai\lab\Rokomari.com\Security Reports ZAP\Screenshot 2026-12-11 051831.png

| Item | Repository location | Purpose | Evidence/status |

| --- | --- | --- | --- |

| Playwright/pytest project | automation/ | Public smoke, search, BDD/POM, and safety-policy tests | Public/blocked behavior; registration and login are not live-executed |

| BDD scenarios | automation/features/ | Gherkin specifications | Partial implementation; 46 scenarios are not all executed |

| Test modules | automation/tests/ | Smoke, search, BDD architecture, and production-safety tests | 26 tests collect; repository execution record includes 10-pass/1-fail safety result |

| Local JMeter mock | tests/performance/local_mock_server.py | Loopback HTTP responses for JMeter validation | Two-sample script-validation evidence |

| Local JMeter plan | tests/performance/rokomari_public_readonly_test.jmx | Property-controlled safe JMeter plan | Defaults to LOCAL_MOCK/127.0.0.1:8080 |

| Historical live JMeter plan | ST421_Task8_Load_Test/01_Test_Plan/ST421_Rokomari_Load_Test.jmx | Low-volume Rokomari GET run plan | Nine-sample historical JTL; configuration mismatch exists |

| ZAP artifacts | Security Reports ZAP/ | Passive/public-page scanner reports and screenshots | Scanner observations only; no confirmed exploitability |
