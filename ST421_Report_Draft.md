# **1 | Introduction**

## 1.1 | About Rokomari.com

Rokomari.com is one of Bangladesh's leading online bookstores and e-commerce platforms for books and related products. It allows customers to browse and purchase books, stationery, gifts, and other items through a website and mobile application.

The platform provides product search, category browsing, author and publisher filters, shopping cart, checkout, account management, reviews, and promotional offers. It may also offer wishlists, order tracking, cash on delivery, and multiple digital payment options. This report focuses on testing selected user-facing features of Rokomari.com to evaluate their functionality, usability, and reliability.

## 1.2 | My 3 features and why I chose them

Rokomari.com provides many important features, but the following 10 features were initially considered for testing:

1. Search for a book
2. Filter books by author or publisher
3. User registration and login

### Selected features

| Number | Selected feature                    | Reason for selection                                                                                                                                                                                                          |
| -----: | ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      1 | User registration and login         | This feature controls account creation and secure access to personalized services. It can be tested for valid and invalid credentials, required fields, password rules, duplicate registration, session behavior, and logout. |
|      2 | Search for a book                   | This feature is one of the primary ways customers find books in a large catalogue. It can be tested for exact and partial matches, empty queries, invalid input, spelling variations, no-result states, and result relevance. |
|      3 | Filter books by author or publisher | This feature helps users narrow down a large catalogue and find products associated with a particular author or publisher. It can be tested for valid selections, combined filters, no-result states, and clearing filters.   |

These features cover account access, catalogue discovery, and search refinement in the customer journey.

## 1.3 | Test environment and tools

| Category         | Available options       |
| ---------------- | ----------------------- |
| Operating system | Windows 11              |
| Browser          | Google Chrome           |
| Device           | laptop                  |
| Network          | Wi-Fi                   |
| Test account     | test account            |
| Test environment | Live/production website |
|                  |                         |

### Testing tools

| Tool category       | Option                            | Intended use                                |
| ------------------- | --------------------------------- | ------------------------------------------- |
|                     |                                   |                                             |
|                     |                                   |                                             |
| Browser automation  | Playwright                        | Automate repeated UI and end-to-end tests   |
|                     |                                   |                                             |
| Performance testing | Apache JMeter                     | Check response time and behavior under load |
|                     |                                   |                                             |
|                     |                                   |                                             |
|                     |                                   |                                             |
| Screen capture      | Snipping Tool, Greenshot, or Loom | Capture screenshots or videos               |
| Documentation       | Microsoft Word or Markdown        | Prepare the report                          |

**Evidence limitation:** Tool names and the example environment are not accompanied by version information or execution artifacts. Versions and successful tool usage must not be claimed as verified until corresponding evidence is provided.

# **2 | Task 1 - Requirement Analysis**

## 2.1 | My requirement (user story and business rules)

The selected project scope is user registration/login, search for a book, and author/publisher filtering. No separate original requirement document or original student user-story text was found. The following user stories and business-rule statements are therefore **provisional scope summaries**, not restored or reconstructed historical requirements.

### Provisional user stories

| ID   | User story                                                                                                                |
| ---- | ------------------------------------------------------------------------------------------------------------------------- |
| US-1 | As a customer, I want to create an account and log in securely so that I can access my account and personalized services. |
| US-2 | As a customer, I want to search for a book so that I can find a relevant title or related catalogue item.                 |
| US-3 | As a customer, I want to filter the book catalogue by author or publisher so that I can narrow the displayed results.     |

### Provisional business rules

| Rule ID | Rule                                                                                                                             |
| ------- | -------------------------------------------------------------------------------------------------------------------------------- |
| BR-1    | Registration and login must reject invalid credentials or incomplete required fields and must apply password rules consistently. |
| BR-2    | Duplicate registration and account-state behavior must be handled clearly and consistently.                                      |
| BR-3    | Search must accept a user-entered keyword and return a catalogue result set or an accurate no-result state.                      |
| BR-4    | Search results must remain consistent with the entered keyword and must not claim a match for unrelated products.                |
| BR-5    | Author/publisher filters must show matching catalogue results and allow a customer to clear or combine applied filters.          |
| BR-6    | Invalid or empty filter selections must not produce misleading results or a false success state.                                 |

**Source and limitation:** These statements summarize the three selected features documented in this report. They do not establish verified application behavior or the student's original requirements. Confirmation requires application evidence, screenshots, or a signed requirement statement.

## 2.2 | Human-first scenario list

The workspace provides `ST421_Human_First_Scenario_List.md` as the human-authored scenario source. It contains 46 candidate scenarios across the three selected features: 17 for registration/login, 14 for search, and 15 for author/publisher filtering.

The document itself explicitly states that these scenarios are a candidate list and have not been executed. It also warns that “human-first” should be used only if the scenarios genuinely existed before AI assistance. Therefore, the evidence below is used as a **human-authored baseline**; it is not presented as proven pre-AI work unless the student can provide the original dated prompt/history or shared-chat record.

### A. Registration and login

| Scenario ID | Test scenario                                                            | Test objective                               | Expected behavior                                                                                                    |
| ----------- | ------------------------------------------------------------------------ | -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| REG-01      | Register using valid information                                         | Verify successful user registration          | The system should accept valid registration information and create an account.                                       |
| REG-02      | Register with empty required fields                                      | Verify mandatory-field validation            | The system should prevent submission or identify the required fields.                                                |
| REG-03      | Register with an invalid email format                                    | Verify email validation                      | The system should reject an incorrectly formatted email address.                                                     |
| REG-04      | Register with an invalid or incomplete phone number                      | Verify phone-number validation               | The system should reject invalid phone-number input according to its validation rules.                               |
| REG-05      | Register with a password that does not satisfy applicable password rules | Verify password-policy enforcement           | The system should reject a password that does not meet the displayed requirements.                                   |
| REG-06      | Register with a password that satisfies applicable password rules        | Verify acceptance of a valid password        | The system should accept a password that satisfies the applicable requirements.                                      |
| REG-07      | Register using an already-registered email or phone number               | Verify duplicate-account prevention          | The system should prevent duplicate registration and provide appropriate feedback.                                   |
| REG-08      | Register with mismatched password and confirmation fields                | Verify password-confirmation validation      | The system should prevent registration when the password fields do not match.                                        |
| LOG-01      | Log in using valid credentials                                           | Verify successful authentication             | The system should authenticate the user and provide access to the appropriate authenticated area.                    |
| LOG-02      | Log in using an incorrect password                                       | Verify invalid-password handling             | The system should reject authentication and display appropriate feedback.                                            |
| LOG-03      | Log in using an unregistered email or phone number                       | Verify handling of unknown accounts          | The system should not authenticate an unregistered account.                                                          |
| LOG-04      | Log in with empty credentials                                            | Verify required login fields                 | The system should prevent submission or display appropriate validation feedback.                                     |
| LOG-05      | Log in with an invalid email or phone-number format                      | Verify login-input validation                | The system should handle invalid input appropriately.                                                                |
| LOG-06      | Navigate between pages while authenticated                               | Verify session persistence during navigation | The authenticated session should remain valid during normal navigation, subject to the application's session policy. |
| LOG-07      | Refresh a page after successful login                                    | Verify session persistence after refresh     | The system should maintain or restore the authenticated state according to its session policy.                       |
| LOG-08      | Log out from an authenticated account                                    | Verify logout functionality                  | The system should terminate the authenticated session and return the user to an unauthenticated state.               |
| LOG-09      | Attempt to access an authenticated page after logout                     | Verify session termination                   | The system should not allow access to protected account functionality using the terminated session.                  |

### B. Search

| Scenario ID | Test scenario                                         | Test objective                        | Expected behavior                                                                                               |
| ----------- | ----------------------------------------------------- | ------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| SRCH-01     | Search using an exact book title                      | Verify exact-match search             | The system should return relevant results matching the entered title.                                           |
| SRCH-02     | Search using a partial book title                     | Verify partial-match search           | The system should return relevant results matching the entered partial title, where supported.                  |
| SRCH-03     | Search using an exact author name                     | Verify author-based search            | The system should return relevant books associated with the specified author.                                   |
| SRCH-04     | Search using a partial author name                    | Verify partial author search          | The system should return relevant author or book results where applicable.                                      |
| SRCH-05     | Submit an empty search query                          | Verify empty-query handling           | The system should handle an empty query without an unexpected error.                                            |
| SRCH-06     | Search using only whitespace                          | Verify whitespace-only input handling | The system should handle whitespace-only input appropriately.                                                   |
| SRCH-07     | Search using special characters or unusual input      | Verify invalid-input handling         | The system should handle unusual input without breaking the search interface.                                   |
| SRCH-08     | Search using a misspelled book title                  | Verify spelling-variation handling    | The system should return relevant results if supported or clearly indicate that no relevant results were found. |
| SRCH-09     | Search using a spelling variation of an author's name | Verify author-name variation handling | The system should provide relevant results where supported by its search mechanism.                             |
| SRCH-10     | Search using a query with no matching results         | Verify no-result handling             | The system should display an appropriate no-results message or empty state.                                     |
| SRCH-11     | Search using a query with multiple matching results   | Verify result relevance               | The system should display results relevant to the entered search terms.                                         |
| SRCH-12     | Search using different letter cases                   | Verify case handling                  | Search results should follow the application's case-handling behavior without unexpected inconsistencies.       |
| SRCH-13     | Search using leading or trailing spaces               | Verify query normalization            | The system should handle unnecessary surrounding spaces appropriately.                                          |
| SRCH-14     | Search using a broad or common keyword                | Verify relevance for broad queries    | The system should return relevant items rather than unrelated items where possible.                             |

### C. Author and publisher filtering

| Scenario ID | Test scenario                                               | Test objective                              | Expected behavior                                                                                |
| ----------- | ----------------------------------------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| FIL-01      | Apply a valid author filter                                 | Verify author filtering                     | The system should display books associated with the selected author.                             |
| FIL-02      | Apply a valid publisher filter                              | Verify publisher filtering                  | The system should display books associated with the selected publisher.                          |
| FIL-03      | Select an author associated with multiple available books   | Verify multiple-result author filtering     | The system should display available books associated with that author.                           |
| FIL-04      | Select a publisher associated with multiple available books | Verify multiple-result publisher filtering  | The system should display available books associated with that publisher.                        |
| FIL-05      | Apply an author filter that produces no matching books      | Verify empty author-filter results          | The system should display an appropriate empty-result state.                                     |
| FIL-06      | Apply a publisher filter that produces no matching books    | Verify empty publisher-filter results       | The system should display an appropriate empty-result state.                                     |
| FIL-07      | Apply author and publisher filters together                 | Verify combined filtering                   | The system should display results satisfying both selected filter conditions, if supported.      |
| FIL-08      | Apply multiple filter selections                            | Verify multiple-selection behavior          | The system should apply the selected filters according to its filtering logic.                   |
| FIL-09      | Change an already-selected author filter                    | Verify author-filter updating               | The displayed results should reflect the newly selected author.                                  |
| FIL-10      | Change an already-selected publisher filter                 | Verify publisher-filter updating            | The displayed results should reflect the newly selected publisher.                               |
| FIL-11      | Clear the selected author filter                            | Verify author-filter removal                | The author filter should be removed and the results should update accordingly.                   |
| FIL-12      | Clear the selected publisher filter                         | Verify publisher-filter removal             | The publisher filter should be removed and the results should update accordingly.                |
| FIL-13      | Clear all applied filters                                   | Verify complete filter reset                | All selected filters should be removed and the unfiltered result set should be restored.         |
| FIL-14      | Apply filters after performing a search                     | Verify search-and-filter interaction        | The system should apply filters to the relevant search results, according to supported behavior. |
| FIL-15      | Navigate between result pages with filters active           | Verify filter persistence during pagination | The selected filters should remain applied when navigating through filtered results.             |

### Human-first scenario summary

| Feature                    | Scenario IDs                   |       Number |
| -------------------------- | ------------------------------ | -----------: |
| Registration and login     | REG-01–REG-08; LOG-01–LOG-09 |           17 |
| Search                     | SRCH-01–SRCH-14               |           14 |
| Author/publisher filtering | FIL-01–FIL-15                 |           15 |
| **Total**            |                                | **46** |

**Execution status:** Candidate scenarios only; no execution or pass/fail result is established by the human-first source. Actual fields, password rules, supported search variations, filter combinations, and pagination must be verified against Rokomari.com before final test execution.

## 2.3 | Prompt and AI output

**Original prompt:** **[NOT PROVIDED]** No original Task 1 prompt was found.

**Clearly labeled substitute prompt (not the original prompt):**

```text
Act as an evidence-focused software testing analyst for the ST421 project. The application under test is Rokomari.com (https://www.rokomari.com).

Using only facts supported by the supplied workspace or observed application behavior, analyze the three selected features:
1. User registration and login.
2. Search for a book.
3. Author and publisher filtering.

Produce a requirement-analysis package with the following sections:
1. Provisional user stories for the three selected features.
2. Provisional business rules, clearly marked as unverified if no requirement document is available.
3. Human-first test scenarios for registration/login, search, and author/publisher filtering.
4. Positive, negative, validation, session, relevance, empty-result, and filter-interaction scenarios.
5. A final acceptance-criteria and test-scenario package suitable for manual review.

Follow these constraints:
- Do not present assumptions or generated suggestions as observed application behavior.
- Do not claim that a scenario was written before AI assistance unless a dated original or shared chat is supplied.
- Do not invent actual registration fields, password rules, login methods, search behavior, filter combinations, pagination, screenshots, test results, prompts, or AI output.
- Mark unknown or unsupported details as "Not verified", "Not applicable", or "Not verifiable from available files".
- Keep every scenario testable and give a precise test objective and expected result.
- Identify scope assumptions and evidence gaps explicitly.
- Preserve a clear distinction between human-authored baseline material, AI-generated suggestions, manual verification, and final acceptance criteria.
- Cite or identify the workspace artifact supporting each factual claim when an artifact exists.

The current workspace evidence identifies 46 candidate scenarios: 17 for registration/login, 14 for search, and 15 for author/publisher filtering. Treat these as a human-authored baseline only; do not describe them as proven human-first work without the original pre-AI record.
```

**Limitation:** 

**AI output:** **[NOT PROVIDED]** No corresponding AI-generated requirement analysis or scenario output was found.

Because neither artifact is available, this report does not reconstruct or present a replacement prompt/output as original. Exact prompt recovery is required before Appendix A can be completed.

## 2.4 | Manual Review Table

| # | AI item                                                 | How I checked it                                                               | Verdict        | Evidence                                                                                                            | Action taken                                                     |
| - | ------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------- | ------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| 1 | Requirement analysis for US-1 to US-3                   | Compared the scope with section 1.2 and the section inventory in the workspace | Not verifiable | Section 1.2 identifies registration/login, search, and author/publisher filtering; no original AI output is present | Marked as unavailable; did not claim the items were AI-generated |
| 2 | Registration/login acceptance ideas                     | Compared the ideas with the rationale in section 1.2                           | Not verifiable | `ST421_Report_Draft.md`, section 1.2                                                                              | Retained as proposed scope only                                  |
| 3 | Search acceptance ideas                                 | Compared the ideas with the rationale in section 1.2                           | Not verifiable | `ST421_Report_Draft.md`, section 1.2                                                                              | Retained as proposed scope only                                  |
| 4 | Author/publisher filter acceptance ideas                | Compared the ideas with the rationale in section 1.2                           | Not verifiable | `ST421_Report_Draft.md`, section 1.2                                                                              | Retained as proposed scope only                                  |
| 5 | AI omissions relative to the 46-scenario human baseline | Searched the workspace for the original Task 1 AI output and prompt            | Not verifiable | No Task 1 AI output or prompt is available                                                                          | Could not determine omissions; added no retrospective AI claim   |

The allowed verdict values are: Correct, Partly correct, Wrong, Invented, Not verifiable, and Missed by AI. AI items 1–4 cannot yet be reviewed because no actual AI Task 1 output exists. Row 5 also remains not verifiable because omissions cannot be established without the AI response.

## 2.5 | Human vs AI comparison

**[NOT VERIFIABLE FROM AVAILABLE FILES]** A comparison cannot be completed because the original human-first list and the original AI output are both missing.

No additions, omissions, or incorrect assumptions are attributed to AI in this report. The comparison must be populated only after P1 and P2, or their exact shared-chat evidence, become available.

## 2.6 | Final acceptance criteria and test scenarios

The following is a **provisional final review package**. It is intended to guide later testing and remains subject to verification against Rokomari.com behavior and the student's final requirement document.

### AC-1: User registration and login

| ID     | Derived scenarios      | Final acceptance criterion                                                                                                |
| ------ | ---------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| AC-1.1 | REG-01, REG-05, REG-06 | Complete, valid registration information is accepted according to the applicable validation rules and creates an account. |
| AC-1.2 | REG-02, REG-03, REG-04 | Empty, malformed, incomplete, or unsupported required fields are rejected with clear validation feedback.                 |
| AC-1.3 | REG-07                 | An already-registered email or phone number is not accepted as a new account and receives appropriate feedback.           |
| AC-1.4 | REG-08                 | Mismatched password and confirmation fields are rejected if password confirmation is supported.                           |
| AC-1.5 | LOG-01                 | Valid credentials authenticate the user and grant access to the appropriate authenticated area.                           |
| AC-1.6 | LOG-02, LOG-03, LOG-05 | Incorrect, unknown, or malformed credentials are rejected without granting protected access.                              |
| AC-1.7 | LOG-04                 | Empty login credentials are blocked or receive appropriate required-field feedback.                                       |
| AC-1.8 | LOG-06, LOG-07         | Authentication remains consistent with the observed session policy during navigation and refresh.                         |
| AC-1.9 | LOG-08, LOG-09         | Logout terminates protected access and a terminated session cannot reopen authenticated functionality.                    |

### AC-2: Search for a book

| ID     | Derived scenarios | Final acceptance criterion                                                                                               |
| ------ | ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| AC-2.1 | SRCH-01           | An exact book title returns relevant matching catalogue results.                                                         |
| AC-2.2 | SRCH-02           | A partial book title returns relevant results where partial matching is supported.                                       |
| AC-2.3 | SRCH-03, SRCH-04  | Author-name searches return relevant associated books or author results where supported.                                 |
| AC-2.4 | SRCH-05, SRCH-06  | Empty or whitespace-only searches are handled safely without an unexpected error.                                        |
| AC-2.5 | SRCH-07           | Special characters or unusual input do not break the interface and receive appropriate handling.                         |
| AC-2.6 | SRCH-08, SRCH-09  | Misspellings or spelling variations return relevant alternatives or a clear no-result response where supported.          |
| AC-2.7 | SRCH-10           | Queries with no matches display an appropriate empty state.                                                              |
| AC-2.8 | SRCH-11, SRCH-14  | Multiple matches and broad keywords remain relevant to the entered search terms.                                         |
| AC-2.9 | SRCH-12, SRCH-13  | Letter case and unnecessary surrounding spaces are handled consistently and do not introduce unexpected inconsistencies. |

### AC-3: Author/publisher filtering

| ID     | Derived scenarios | Final acceptance criterion                                                                         |
| ------ | ----------------- | -------------------------------------------------------------------------------------------------- |
| AC-3.1 | FIL-01, FIL-03    | A valid author filter displays available books associated with that author.                        |
| AC-3.2 | FIL-02, FIL-04    | A valid publisher filter displays available books associated with that publisher.                  |
| AC-3.3 | FIL-05, FIL-06    | Empty author or publisher filter results display an appropriate empty state.                       |
| AC-3.4 | FIL-07, FIL-08    | Combined or multiple filters are applied according to the application's supported filtering logic. |
| AC-3.5 | FIL-09, FIL-10    | Changing a selected author or publisher updates the result set consistently.                       |
| AC-3.6 | FIL-11, FIL-12    | Clearing an author or publisher filter removes that selection and updates the results.             |
| AC-3.7 | FIL-13            | Clearing all filters restores the appropriate unfiltered result set.                               |
| AC-3.8 | FIL-14            | Filters apply to search results according to supported search-and-filter behavior.                 |
| AC-3.9 | FIL-15            | Active filters remain applied during pagination if pagination is available.                        |

### Traceability

| Acceptance area | Requirement source                                     | Verification needed                                                   |
| --------------- | ------------------------------------------------------ | --------------------------------------------------------------------- |
| AC-1            | US-1, BR-1 and BR-2; REG-01–REG-08 and LOG-01–LOG-09 | Registration/login test account and screenshots or execution evidence |
| AC-2            | US-2, BR-3 and BR-4; SRCH-01–SRCH-14                  | Search results and browser evidence                                   |
| AC-3            | US-3, BR-5 and BR-6; FIL-01–FIL-15                    | Catalogue navigation and filter screenshots or browser evidence       |

**Acceptance status:** **Pending evidence.** The criteria above are a provisional working scope, not a confirmed pass/fail requirement baseline.

# **5 | Result Analysis — Two Runs, AI Root-Cause Claims, and Verification**

## 5.1 | Raw results of 2 runs

Two safe, public-only automation runs were executed using the same six-test selection.

| Run | Collected | Passed | Failed | Skipped | Errors | Duration |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `run_1001` | 6 | 5 | 1 | 0 | 0 | 138.201 s |
| `run_1002` | 6 | 5 | 1 | 0 | 0 | 146.229 s |

Both runs failed `SRCH-10`: the no-results query `zzzz-no-such-rokomari-book-xyz-2026` produced 49 result cards instead of zero. Each run folder contains the raw summary, test logs, screenshots, traces, and execution metadata.

## 5.2 | AI analysis and my verification

The survey-script HTTP 503 was considered as a possible cause because it appears in both test logs. The pytest output from both runs instead identifies the failed result-card assertion (`49 != 0`), so the 503 is not established as the direct cause. An identical second run reproduced the failure. Screenshots from both runs show a populated catalogue while the query remains in the URL. The symptom is confirmed; the application or locator root cause remains undetermined.

No earlier Task 4 AI transcript was saved; these are retrospective hypotheses, not quotations. The claim-by-claim analysis is included in the [Task 4 report](automation/docs/task4_test_result_analysis.md).

## 5.3 | Test Summary Report

**Overall result: FAIL — repeatable no-results search discrepancy.** Each run passed five tests and failed one. This six-test selection is not a full-suite result: 46 source scenarios are listed in the repository, and registration, login, filters, and other search cases were not covered.

See the [full Task 4 analysis](automation/docs/task4_test_result_analysis.md), [Run 1 evidence](automation/evidence/run_1001/), [Run 2 evidence](automation/evidence/run_1002/), and [test summary report](automation/evidence/task4/test_summary_report.md).
