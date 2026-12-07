# ST421 Task 3 - Three Implemented Review Changes

| Change ID | Related review comment | Original problem | Proposed correction | Expected benefit | Risk |
| --- | --- | --- | --- | --- | --- |
| CHG-01 | AI-REV-001 | `is_blocked_navigation()` used exact path membership, so protected subpaths could escape the block. | Match each blocked path exactly or by a `/`-bounded prefix and add subpath unit cases. | Closes protected-route subpath gaps in the browser safety guard. | A future legitimate Rokomari public route with an identical prefix would be blocked; unit tests constrain classification. |
| CHG-02 | AI-REV-002 | Public search test used body-string/length fallbacks that could pass an unrelated or error page. | Reject known errors, verify the search URL, and distinguish no-result versus result-card cases. | Produces scenario-relevant positive and negative search evidence. | Live catalog volatility can change result availability. |
| CHG-03 | AI-REV-003 | BDD no-results assertion depended on body length and absence of two error strings. | Require zero result cards after a synthetic no-result query. | Directly validates the empty-result outcome instead of a generic page length. | Rokomari may render a no-result message without removing stale or differently located cards. |
