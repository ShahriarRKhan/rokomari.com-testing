# Phase 3 - JMeter Script Design

**Status:** Created for review
**JMeter target:** Apache JMeter 5.6.3
**Default environment:** `LOCAL_MOCK`

## 1. Test-plan file

The test plan is:

- `tests/performance/rokomari_public_readonly_test.jmx`

The plan is parameterized and defaults to loopback HTTP on port 8080.

## 2. Components

The test plan contains:

- Test Plan and User Defined Variables
- HTTP Header Manager
- HTTP Cookie Manager
- HTTP Request Defaults
- Thread Group
- JSR223 Environment and Authorization Guard
- Two HTTP GET samplers
- Constant timers
- Response assertions
- No embedded-resource requests
- No CSV data set
- No Backend Listener
- No plugins

## 3. Parameterization

Key variables:

| Variable | Default | Purpose |
|
|---|---|---|
| `environment` | `LOCAL_MOCK` | Selects the only safe default target |
| `base_scheme` | `http` | Protocol |
| `base_host` | `127.0.0.1` | Host |
| `base_port` | `8080` | Port |
| `search_term` | `Himu` | Synthetic mock search value |
| `search_path` | `/search` | Mock search route |
| `connect_timeout_ms` | `5000` | Connect timeout |
| `response_timeout_ms` | `10000` | Response timeout |
| `thread_count` | `1` | Validation concurrency |
| `ramp_up_seconds` | `1` | Ramp-up |
| `duration_seconds` | `30` | Scheduler duration |
| `loop_count` | `1` | Loop count |
| `think_time_ms` | `1000` | Pacing |
| `authorization_confirmed` | `FALSE` | Explicit authorization confirmation |
| `authorization_record` | `NOT_PROVIDED` | Authorization-record verification marker |

The JMX can be overridden through JMeter properties or a maintained properties file.

## 4. Environment separation

The guard recognizes:

- `LOCAL_MOCK`
- `AUTHORIZED_STAGING`
- `AUTHORIZED_PRODUCTION`

Local mock execution is restricted to loopback hosts.

Staging and production require:

- `authorization_confirmed=TRUE`
- `authorization_record` to be something other than `NOT_PROVIDED`

Production also requires a Rokomari host and is not activated merely by replacing a URL.

This guard is a fail-safe for script configuration. It does not itself prove that a supplied authorization is genuine or complete.

## 5. HTTP design

Samplers are read-only GET requests:

1. `Mock Homepage GET`: `/`
2. `Mock Public Search GET`: `${search_path}` with encoded `q=${search_term}`

The first request is representative of an observed public-journey category only in the mock; it is not a verified Rokomari endpoint contract.

No login, signup, cart, checkout, payment, account, or third-party host request is included.

## 6. Assertions

Mock-only response markers are asserted:

- Homepage body contains `ST421_MOCK_HOME`
- Search body contains `ST421_MOCK_SEARCH`

Because these markers are mock-specific, they must not be copied into Rokomari tests unless an authorized environment is verified to provide the same response markers.

## 7. Pacing

Each sampler includes a constant timer based on `think_time_ms`. It is placed below the sampler so JMeter applies it after that sampler.

The default is one thread, one loop, a 1-second ramp, and 1-second think time. This is intentionally a small smoke validation, not a load-test workload.

## 8. JMeter compatibility

- Target JMeter: 5.6.3
- Script language: Groovy
- Groovy is supplied by JMeter for JSR223 components in normal JMeter distributions
- No third-party JMeter plugin is required
- Official JMeter CLI remains the primary execution engine
- The VS Code JMeter visualizer can edit or execute the plan if it correctly invokes the configured JMeter installation

## 9. Result capture

The JMX does not silently add a listener. Phase 4 or Phase 5 should validate JTL generation using CLI options.

Expected CLI result options for later validation:

```powershell
-n -t tests/performance/rokomari_public_readonly_test.jmx -l evidence/task8/run_01/results.jtl -j evidence/task8/run_01/jmeter.log -Jbase_host=127.0.0.1 -Jbase_port=8080
```

Dashboard generation should be separate and non-destructive:

```powershell
jmeter -g evidence/task8/run_01/results.jtl -o evidence/task8/run_01/dashboard
```

## 10. Safety limitations

The JMX guard blocks loopback escape for `LOCAL_MOCK`, blocks staging or production when authorization values are missing, and blocks a production-host mismatch.

The guard is not a substitute for:

- Written authorization
- Scope review
- Target-owner approval
- Approved source IPs
- Approved concurrency and RPS
- Approved date/window
- Stop thresholds and emergency contacts

## 11. Manual review status

Manual review remains pending by the student. No suggested component is presented as reviewed or accepted until the student reviews the evidence.
