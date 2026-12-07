# ST421 Task 1 — Human-First Scenario List

**Suggested filename:** `ST421_Task1_Human_First_Scenario_List.md`
**Report section:** 2.2 — Human-first scenario list
**Application Under Test (AUT):** Rokomari.com
**Application URL:** https://www.rokomari.com

## Objective

Identify test scenarios for the three selected feature areas: registration/login, search, and author/publisher filtering. The scenarios cover expected user behavior, invalid inputs, validation, state management, result relevance, filter interaction, and empty-result handling.

> **Academic integrity note:** Use the label “human-first” only if these scenarios were genuinely written before AI assistance. If prepared retrospectively, disclose that they were prepared afterward and use them as a human-authored baseline rather than claiming they predated AI use.

---

## A. Registration and Login

| Scenario ID | Test scenario                                                                | Test objective                               | Expected behavior                                                                                                    |
| ----------- | ---------------------------------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| REG-01      | Register using valid information                                             | Verify successful user registration          | The system should accept valid registration information and create an account.                                       |
| REG-02      | Register with empty required fields                                          | Verify mandatory-field validation            | The system should prevent submission or identify the required fields.                                                |
| REG-03      | Register with an invalid email format                                        | Verify email validation                      | The system should reject an incorrectly formatted email address.                                                     |
| REG-04      | Register with an invalid or incomplete phone number                          | Verify phone-number validation               | The system should reject invalid phone-number input according to its validation rules.                               |
| REG-05      | Register with a password that does not satisfy the applicable password rules | Verify password-policy enforcement           | The system should reject a password that does not meet the displayed requirements.                                   |
| REG-06      | Register with a password that satisfies the applicable password rules        | Verify acceptance of a valid password        | The system should accept a password that satisfies the applicable requirements.                                      |
| REG-07      | Register using an already-registered email address or phone number           | Verify duplicate-account prevention          | The system should prevent duplicate registration and provide appropriate feedback.                                   |
| REG-08      | Register with mismatched password and confirmation fields, if applicable     | Verify password-confirmation validation      | The system should prevent registration when the password fields do not match.                                        |
| LOG-01      | Log in using valid credentials                                               | Verify successful authentication             | The system should authenticate the user and provide access to the appropriate authenticated area.                    |
| LOG-02      | Log in using an incorrect password                                           | Verify invalid-password handling             | The system should reject authentication and display appropriate feedback.                                            |
| LOG-03      | Log in using an unregistered email address or phone number                   | Verify handling of unknown accounts          | The system should not authenticate an unregistered account.                                                          |
| LOG-04      | Log in with empty credentials                                                | Verify required login fields                 | The system should prevent submission or display appropriate validation feedback.                                     |
| LOG-05      | Log in with an invalid email or phone-number format                          | Verify login-input validation                | The system should handle invalid input appropriately.                                                                |
| LOG-06      | Navigate between pages while authenticated                                   | Verify session persistence during navigation | The authenticated session should remain valid during normal navigation, subject to the application's session policy. |
| LOG-07      | Refresh a page after successful login                                        | Verify session persistence after refresh     | The system should maintain or restore the authenticated state according to its session policy.                       |
| LOG-08      | Log out from an authenticated account                                        | Verify logout functionality                  | The system should terminate the authenticated session and return the user to an unauthenticated state.               |
| LOG-09      | Attempt to access an authenticated page after logout                         | Verify session termination                   | The system should not allow access to protected account functionality using the terminated session.                  |

## B. Search

| Scenario ID | Test scenario                                         | Test objective                        | Expected behavior                                                                                                |
| ----------- | ----------------------------------------------------- | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| SRCH-01     | Search using an exact book title                      | Verify exact-match search             | The system should return relevant results matching the entered title.                                            |
| SRCH-02     | Search using a partial book title                     | Verify partial-match search           | The system should return relevant results matching the entered partial title, where supported.                   |
| SRCH-03     | Search using an exact author name                     | Verify author-based search            | The system should return relevant books associated with the specified author.                                    |
| SRCH-04     | Search using a partial author name                    | Verify partial author search          | The system should return relevant author or book results where applicable.                                       |
| SRCH-05     | Submit an empty search query                          | Verify empty-query handling           | The system should handle an empty query without an unexpected error.                                             |
| SRCH-06     | Search using only whitespace                          | Verify whitespace-only input handling | The system should handle whitespace-only input appropriately.                                                    |
| SRCH-07     | Search using special characters or unusual input      | Verify invalid-input handling         | The system should handle unusual input without breaking the search interface.                                    |
| SRCH-08     | Search using a misspelled book title                  | Verify spelling-variation handling    | The system should return relevant results if supported, or clearly indicate that no relevant results were found. |
| SRCH-09     | Search using a spelling variation of an author's name | Verify author-name variation handling | The system should provide relevant results where supported by its search mechanism.                              |
| SRCH-10     | Search using a query with no matching results         | Verify no-result handling             | The system should display an appropriate no-results message or empty state.                                      |
| SRCH-11     | Search using a query with multiple matching results   | Verify result relevance               | The system should display results relevant to the entered search terms.                                          |
| SRCH-12     | Search using different letter cases                   | Verify case-handling behavior         | Search results should follow the application's case-handling behavior without unexpected inconsistencies.        |
| SRCH-13     | Search using leading or trailing spaces               | Verify query normalization            | The system should handle unnecessary surrounding spaces appropriately.                                           |
| SRCH-14     | Search using a broad or common keyword                | Verify relevance for broad queries    | The system should return results relevant to the entered keyword rather than unrelated items where possible.     |

## C. Author and Publisher Filtering

| Scenario ID | Test scenario                                                                | Test objective                              | Expected behavior                                                                                                 |
| ----------- | ---------------------------------------------------------------------------- | ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| FIL-01      | Apply a valid author filter                                                  | Verify author filtering                     | The system should display books associated with the selected author.                                              |
| FIL-02      | Apply a valid publisher filter                                               | Verify publisher filtering                  | The system should display books associated with the selected publisher.                                           |
| FIL-03      | Select an author associated with multiple available books                    | Verify multiple-result author filtering     | The system should display available books associated with that author.                                            |
| FIL-04      | Select a publisher associated with multiple available books                  | Verify multiple-result publisher filtering  | The system should display available books associated with that publisher.                                         |
| FIL-05      | Apply an author filter that produces no matching books                       | Verify empty author-filter results          | The system should display an appropriate empty-result state.                                                      |
| FIL-06      | Apply a publisher filter that produces no matching books                     | Verify empty publisher-filter results       | The system should display an appropriate empty-result state.                                                      |
| FIL-07      | Apply author and publisher filters together                                  | Verify combined filtering                   | The system should display results satisfying both selected filter conditions, if combined filtering is supported. |
| FIL-08      | Apply multiple filter selections, if supported                               | Verify multiple-selection behavior          | The system should apply the selected filters according to its filtering logic.                                    |
| FIL-09      | Change an already-selected author filter                                     | Verify author-filter updating               | The displayed results should reflect the newly selected author.                                                   |
| FIL-10      | Change an already-selected publisher filter                                  | Verify publisher-filter updating            | The displayed results should reflect the newly selected publisher.                                                |
| FIL-11      | Clear the selected author filter                                             | Verify author-filter removal                | The author filter should be removed and the results should update accordingly.                                    |
| FIL-12      | Clear the selected publisher filter                                          | Verify publisher-filter removal             | The publisher filter should be removed and the results should update accordingly.                                 |
| FIL-13      | Clear all applied filters                                                    | Verify complete filter reset                | All selected filters should be removed and the unfiltered result set should be restored.                          |
| FIL-14      | Apply filters after performing a search                                      | Verify search-and-filter interaction        | The system should apply filters to the relevant search results, according to supported behavior.                  |
| FIL-15      | Navigate between result pages while filters are active, if pagination exists | Verify filter persistence during pagination | The selected filters should remain applied when navigating through filtered results.                              |

---

## Scenario Summary

| Feature                        | Scenario ID range              | Number of scenarios |
| ------------------------------ | ------------------------------ | ------------------: |
| Registration and Login         | REG-01–REG-08; LOG-01–LOG-09 |                  17 |
| Search                         | SRCH-01–SRCH-14               |                  14 |
| Author and Publisher Filtering | FIL-01–FIL-15                 |                  15 |
| **Total**                |                                |        **46** |

## Initial Testing Considerations

1. **Positive testing:** Verify that valid user actions produce the expected results.
2. **Negative testing:** Verify that invalid, incomplete, or unsupported inputs are handled appropriately.
3. **Input validation:** Examine required fields, password rules, and input variations.
4. **Session management:** Examine authentication persistence, logout, and access after logout.
5. **Search behavior:** Evaluate exact matches, partial matches, spelling variations, empty queries, and result relevance.
6. **Filter interaction:** Examine individual filters, combined filters, empty results, and filter removal.
7. **Error handling:** Verify that invalid operations and empty-result conditions do not cause unexpected application failures.

## Execution and Evidence Status

This document defines candidate test scenarios. It does **not** establish that the scenarios have been executed or passed.

Before converting these scenarios into final test cases or acceptance criteria:

- Verify the actual registration fields and password rules in the application.
- Verify whether login supports email, phone number, or both.
- Verify the actual search behavior and whether spelling correction is supported.
- Verify whether author and publisher filters support combined or multiple selections.
- Verify whether pagination exists and whether filters persist across pages.
- Record actual results, screenshots, and evidence separately.
- Mark unsupported or unverified behavior as **Not applicable**, **Not supported**, or **Not verified**, as appropriate; do not present assumptions as observed application behavior.

**Expected report use:** Section 2.2 — Human-first scenario list. These scenarios can later be compared with the AI-generated scenarios in Section 2.3 and evaluated in the Manual Review Table in Section 2.4.

**Example test case schema :**

A test case schema defines the standard structure, fields, and data types required to document and execute a software test consistently= . [[1](https://www.coursera.org/articles/how-to-write-test-cases), [2](https://monday.com/blog/rnd/test-case-template/)]

Core Test Case Schema Fields

| Field                         | Data Type        | Required | Description                                                                     |
| ----------------------------- | ---------------- | -------- | ------------------------------------------------------------------------------- |
| **`test_case_id`**    | String           | Yes      | Unique alphanumeric identifier (e.g.,`TC-001`).                               |
| **`title`**           | String           | Yes      | Short, descriptive name of the functionality being tested.                      |
| **`description`**     | String           | Yes      | Summary of the test objective and scope.                                        |
| **`preconditions`**   | Array / String   | No       | System state, user permissions, or environment setup required before execution. |
| **`test_steps`**      | Array of Objects | Yes      | Ordered list of actions for the tester or automation script to perform.         |
| **`test_data`**       | Object / String  | No       | Specific input values, payloads, or parameters used during the test.            |
| **`expected_result`** | String           | Yes      | The exact anticipated system behavior or output.                                |
| **`actual_result`**   | String           | No       | Observed outcome recorded after test execution.                                 |
| **`status`**          | Enum             | Yes      | Execution state (`Pass`,`Fail`,`Blocked`,`Skipped`,`Pending`).        |
| **`priority`**        | Enum             | No       | Execution urgency (`Critical`,`High`,`Medium`,`Low`).                   |
