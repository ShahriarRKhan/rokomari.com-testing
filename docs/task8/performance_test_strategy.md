# Phase 2 - Performance Test Objective and Scope

**Status:** Proposed for approval
**Date:** 2026-12-07
**Timezone:** UTC+06:00

## 1. Test objective

### 1.1 Primary objective

Validate that the proposed JMeter test plan is structurally correct, readable, repeatable, safely parameterized, and able to produce raw JTL data and an official JMeter HTML dashboard.

The initial controlled execution target is a local mock service. The objective is JMeter script validation and reporting validation, not Rokomari performance measurement.

### 1.2 Rokomari objective limitation

The Rokomari production target cannot be tested under the current evidence set.

**Production status:** NOT AUTHORIZED — DO NOT EXECUTE

No performance claim about Rokomari response time, throughput, scalability, capacity, or peak-load behavior can be derived from this objective.

## 2. Evidence labels

- **VERIFIED** - supported by direct repository or tool evidence.
- **OBSERVED** - seen during existing normal public browsing or existing browser evidence.
- **ASSUMED** - an explicit test-design assumption.
- **PROPOSED** - suggested configuration awaiting approval.
- **UNKNOWN** - unavailable or unverified.
- **NOT AUTHORIZED** - cannot be tested against the live system.

## 3. Target environment

| Environment | Status | Permitted use |
|---|---|---|
| `LOCAL_MOCK` | PROPOSED safe default | JMX syntax, pacing, assertions, JTL, and dashboard validation |
| `LOCAL_APPLICATION` | UNKNOWN / not available in this repository | Not selected for Phase 2 |
| `AUTHORIZED_STAGING` | UNKNOWN | Use only if scope and credentials are supplied |
| `AUTHORIZED_PRODUCTION` | NOT AUTHORIZED | Rokomari load testing blocked |

The test plan must default to `LOCAL_MOCK`.

## 4. Candidate user journeys

Only read-only, public journeys are eligible for future Rokomari testing.

| Journey | Status | Phase 2 decision |
|---|---|---|
| Homepage access | OBSERVED as a public route in existing browser evidence | Candidate only; exact JMeter request path remains to be verified |
| Public book search | OBSERVED in existing Playwright evidence | Candidate only; use mock search in initial validation |
| Search results retrieval | OBSERVED in existing Playwright evidence | Candidate only; no private or mutating API assumed |
| Public book details | UNKNOWN endpoint and route | Do not add until verified |
| Public author/publisher information | UNKNOWN endpoint and route | Do not add until verified |
| Public category/listing | UNKNOWN endpoint and route | Do not add until verified |

Authentication, account registration, cart, checkout, ordering, and payment journeys are excluded.

## 5. Proposed local mock journey

This is a software-validation journey, not a Rokomari journey.

1. GET `/` - return a small HTML document with HTTP 200.
2. GET `/search?q=Himu` - return a small JSON or HTML fixture with HTTP 200.
3. GET `/health` - optional health response used only for local verification.

The exact mock response formats and routes must be implemented consistently with the JMX, but no production Rokomari behavior is claimed.

## 6. Workload model

| Parameter | Proposed value | Label | Reason/source |
|---|---:|---|---|
| Target environment | `LOCAL_MOCK` | VERIFIED / PROPOSED | No authorization or staging exists; local mock is the only approved safe target |
| Virtual users | 1 | PROPOSED | Minimal smoke workload for JMeter/report validation |
| Ramp-up | 1 second | PROPOSED | No ramp behavior needs to be stress-tested in the mock smoke run |
| Steady-state duration | 30 seconds | PROPOSED | Short enough for a local validation run; not a meaningful load-test duration |
| Loop count | 1 iteration | PROPOSED | Small validation default; duration or loops remain parameterized |
| Think time | 1,000 ms constant timer | PROPOSED | Adds pacing and prevents a tight repeated request loop |
| Request sequence | 2 GET requests | PROPOSED | Homepage-like and search-like mock requests |
| Request pacing | 1 request start approximately every 1 second plus timer delays | PROPOSED | Conservative local smoke pacing |
| Request timeout | 5,000 ms connect and 10,000 ms response, proposed | PROPOSED | Parameterized; exact timeout requires no Rokomari evidence |
| Assertions | HTTP 200 and text or JSON marker | PROPOSED | Assertions will be based on known mock responses, not inferred Rokomari behavior |
| Iterations or duration | Parameterized: users, ramp, duration, loops, and timer | PROPOSED | Supports switching safe environments without editing samplers |

Every numerical value in this table is a proposed validation value, not a production workload or Rokomari target.

## 7. HTTP behavior

| Component | Proposed behavior | Label |
|---|---|---|
| HTTP methods | GET only | PROPOSED; read-only mock and production scope |
| Host configuration | Parameterized base URL and protocol | PROPOSED |
| Headers | `Accept`, `Accept-Language: en-US,en;q=0.9`, and `User-Agent: JMeter/Apache-JMeter-5.6.3-ST421-Task8` | PROPOSED for mock validation; no browser impersonation or bypass behavior |
| Cookies | HTTP Cookie Manager included, but no personal or production session cookie hardcoded | PROPOSED |
| Cache | HTTP Cache Manager optional and disabled unless a concrete need is demonstrated | PROPOSED |
| Embedded resources | Disabled | PROPOSED to keep a known request count |
| Redirects | Normal JMeter redirect behavior may be captured, but redirect targets outside the target host must be blocked by validation policy | ASSUMED / PROPOSED |
| TLS | JMeter standard certificate handling; no certificate validation disabling | VERIFIED by policy requirement; implementation pending |

## 8. Test data

The mock search term is proposed as `Himu`, consistent with existing public-search evidence in the project. No personal data or account state is used.

Test data must remain synthetic and externalized into JMeter variables or a neutral data file. No credentials or session tokens are permitted.

## 9. Assertions and expected behavior

Mock validation assertions:

- HTTP response code 200.
- Response body contains a fixture-specific marker.
- JMeter sample is not timed out.
- Redirect or out-of-scope host behavior is rejected.

No Rokomari business correctness is asserted until an authorized staging target and verified response behavior are available.

## 10. Error classification

The JTL and JMeter log must preserve enough data to classify:

- HTTP response code.
- Connection failure.
- Timeout.
- Assertion failure.
- DNS/TLS failure.
- Redirect to an unexpected host.
- Other JMeter errors.

Errors are not to be attributed to Rokomari because the mock is not Rokomari.

## 11. Parameter set

The JMX should expose at minimum:

- `environment`
- `base_scheme`
- `base_host`
- `base_port`
- `search_term`
- `search_path`
- `connect_timeout_ms`
- `response_timeout_ms`
- `thread_count`
- `ramp_up_seconds`
- `duration_seconds`
- `loop_count`
- `think_time_ms`
- `authorization_confirmed`

The `authorization_confirmed` variable must default to `false` and must not enable production merely by URL substitution.

## 12. Environment separation

The test plan must contain three labeled configurations:

1. `LOCAL_MOCK`
2. `AUTHORIZED_STAGING`
3. `AUTHORIZED_PRODUCTION`

Production remains disabled by default. An execution guard must require explicit authorization confirmation and fail before any sampler when a production target is selected without verified authorization.

No authorization secret or private authorization document is stored in source control.

## 13. Out of scope

- Rokomari load testing
- Stress, spike, soak, and endurance testing
- Login, OTP, password reset, registration, and account mutation
- Cart, checkout, payment, and order requests
- Third-party gateways or CDN endpoints
- CAPTCHA or WAF bypass
- Endpoint discovery or crawling
- Capacity or scalability conclusions

## 14. Phase 2 disposition

This phase defines a safe JMeter validation objective and proposed local-mock workload.

All Rokomari performance values remain unknown or not authorized.

The next approval gate is for Phase 3: create and review the JMeter test plan, local mock support if needed, and script-design documentation.
