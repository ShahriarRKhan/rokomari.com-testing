# Phase 1 — Application Reconnaissance

## Scope and safety

Target: live Rokomari.com.

Only public pages were inspected. No registration submission, login submission, OTP request, account mutation, checkout, payment, or destructive action was performed.

## Evidence

- `evidence/run_01/run_metadata/reconnaissance.json`
- `evidence/run_01/run_metadata/filter_reconnaissance.json`
- `evidence/run_01/screenshots/recon_home.png`
- `evidence/run_01/screenshots/recon_login.png`
- `evidence/run_01/screenshots/recon_book_catalogue.png`
- `evidence/run_01/screenshots/recon_himu_search.png`

## Observed public interfaces

| Area | Finding | Classification | Evidence |
| --- | --- | --- | --- |
| Homepage | HTTP 200 and Rokomari homepage title observed. | VERIFIED | `recon_home.png`, reconnaissance JSON |
| Homepage search | Visible text input has ID `desktop_search_field`, name `searchInput`, and placeholder text beginning with `Se`. Visible button exposes accessible name `search`. | VERIFIED | `recon_home.png`, reconnaissance JSON |
| Login URL | `/login` returned HTTP 200 with heading `লগইন করুন`. | VERIFIED | `recon_login.png` |
| Login input | A visible telephone input has ID and name `emailOrPhone`, type `tel`, and placeholder `01XXXXXXXXX`. | VERIFIED | `recon_login.png`, reconnaissance JSON |
| Login modes | Visible controls include `মোবাইল নম্বর`, `ইমেইল`, and `এগিয়ে যান`. | OBSERVED | `recon_login.png` |
| Login alternatives | Facebook and Google login buttons are visible. | OBSERVED | `recon_login.png` |
| Registration route | `/signup` redirected to the homepage in this reconnaissance run. | OBSERVED | Browser run and HTTP navigation |
| Password rules | No password field or password policy was observed without an account-changing registration operation. | NOT_VERIFIED | Login page only |
| Search page | `/search?term=হিমু` returned a 200 result page with search filters and product cards. | VERIFIED | `recon_himu_search.png` |
| Search summary | The Himu search page showed a “Showing 1 to 60 of 130 items” summary. | VERIFIED | Reconnaissance screenshot and fetched page evidence |
| Exact and partial search | Himu search returned visible Himu-related books; no title-level exact-match oracle was established. | OBSERVED | `recon_himu_search.png` |
| Author search | `himu_search` exposed author filter names and Himu-related product entries. | OBSERVED | Reconnaissance JSON and screenshot |
| Book catalogue | `/book` returned HTTP 200 with visible sort controls and filter sections. | VERIFIED | `recon_book_catalogue.png` |
| Author filters | 278 total checkboxes are present on `/book`, including author checkbox IDs such as `authorIds14131`, `authorIds63`, and `authorIds127`. Observable labels include `আগাথা ক্রিস্টি`, `আল মাহমুদ`, and `আহসান হাবীব (কার্টুনিস্ট)`. | OBSERVED | `filter_reconnaissance.json`, `recon_book_catalogue.png` |
| Publisher filters | Observable publisher checkbox labels include `অনন্যা`, `অনুপম প্রকাশনী`, `কাকলী প্রকাশনী`, `প্রথমা প্রকাশন`, `সময় প্রকাশন`, and `অবসর প্রকাশনা সংস্থা`, with `publisherIds` IDs. | OBSERVED | `filter_reconnaissance.json`, `recon_book_catalogue.png` |
| Combined filters | Combined author/publisher interaction was not activated. | NOT_VERIFIED | No state-changing interaction was used |
| Filter clearing | Clear/reset controls were not exercised. | NOT_VERIFIED | No filter interaction was used |
| Empty author/publisher results | No verified impossible author or publisher combination was selected. | NOT_VERIFIED | No filter was activated |
| Pagination | The catalogue screenshot shows numbered result navigation near the result footer. Filter-persistence behavior was not exercised. | OBSERVED/NOT_VERIFIED | `recon_book_catalogue.png` |

## Registration findings

- `/signup` redirected to `/` and did not expose a confirmed registration form.
- The login interface indicates that an absent account may be opened with OTP, but OTP submission was not attempted.
- Email, phone, password, confirmation, validation, duplicate-account, and password-policy behavior are not verified.
- Creating an account or requesting OTP would violate the approved non-state-changing scope.

## Login findings

The public login page exposes a telephone input and mobile/email mode controls, but no login submission or session transition was performed.

The following remain `REQUIRES_AUTHORIZATION`:

- LOG-01 valid credentials
- LOG-02 incorrect password
- LOG-03 unregistered account
- LOG-04 empty credentials
- LOG-05 invalid format
- LOG-06 navigation while authenticated
- LOG-07 refresh while authenticated
- LOG-08 logout
- LOG-09 protected access after logout

## Search findings

The browser verified that the public search endpoint accepts a query and renders search controls and products.

Weak or unverified areas:

- Exact title relevance oracle
- Partial-title relevance oracle
- Search spelling correction
- Case consistency
- Whitespace normalization
- Broad-query ranking
- True no-result empty-state message

## Filter findings

Author and publisher controls are observable in the `/book` DOM and screenshot. The recon did not activate them because the master prompt requires verified but safe UI behavior. Activation should use a known label and be followed by URL/selected-state/result-card assertions.

Conditional or unsupported scenarios:

- FIL-05 and FIL-06 need a verified no-result combination.
- FIL-07 and FIL-08 need interaction evidence for combined/multiple selections.
- FIL-11 to FIL-13 need clear/reset interaction evidence.
- FIL-14 needs a search URL followed by a filter interaction.
- FIL-15 needs verified pagination and active-filter persistence.

## Selector observations

Verified or observed stable locators:

- Homepage search input: `#desktop_search_field`
- Login telephone input: `#emailOrPhone`
- Login telephone placeholder: `01XXXXXXXXX`
- Author filter: `label[for^="authorIds"]` or stable `authorIds*` IDs
- Publisher filter: `label[for^="publisherIds"]` or stable `publisherIds*` IDs
- Sort radio: `#sort0` through `#sort5`
- In-stock checkbox: `#stockOptionForDesk`
- eBook checkbox: `#ebookOptionForDesk`

These IDs are observed public-page facts, not evidence of backend behavior.

## Classification summary

| Classification | Count or scope |
| --- | --- |
| VERIFIED | Homepage, login page, login telephone input, public search page, book catalogue, search and filter controls |
| OBSERVED | Login modes, Facebook/Google alternatives, author/publisher labels, pagination display |
| NOT_VERIFIED | Registration fields/password policy, filter interactions, empty states, session behavior, logout |
| NOT_FOUND | `/signup` registration form in the public reconnaissance run |
| REQUIRES_AUTHORIZATION | Registration and authenticated login scenarios |

## Risks and limitations

- Public content and filter labels can change.
- Some IDs or labels may be generated or localized.
- No backend/API probe was performed.
- Relevance, ranking, and no-result behavior need stronger application-specific oracles.
- Login/registration behavior cannot be claimed without staging or authorized test credentials.
