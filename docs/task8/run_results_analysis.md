# Phase 6 - Run Results Analysis

**Primary evidence:** `evidence/task8/run_03/results.jtl`
**Dashboard evidence:** `evidence/task8/run_03/dashboard/statistics.json`
**Environment:** `LOCAL_MOCK`
**Target:** `127.0.0.1:8080`

## 1. Environment separation

Run 03 is a local mock run. It must not be presented as Rokomari production, staging, or local-application evidence.

No Rokomari host request is present in the JTL. The JTL URL field shows only `127.0.0.1:8080`.

## 2. Required run metrics

| Metric | Run 03 result | Source |
|---|---:|---|
| Total samples | 2 | Raw JTL |
| Successful samples | 2 | Raw JTL |
| Failed samples | 0 | Raw JTL |
| Error rate | 0.00% | Raw JTL |
| p50 latency | 18.5 ms | JMeter dashboard `medianResTime` |
| p95 latency | 34.0 ms | JMeter dashboard `pct2ResTime` |
| p99 latency | 34.0 ms | JMeter dashboard `pct3ResTime` |
| Throughput | 1.912 requests/s | JMeter dashboard `Total.throughput` |
| Minimum latency | 3 ms | Raw JTL |
| Maximum latency | 34 ms | Raw JTL |
| Mean latency | 18.5 ms | Raw JTL |
| Test duration | Approximately 1.043 seconds between sample timestamps; 2 seconds including JMeter thread setup/teardown | JTL timestamps and JMeter summary |

JMeter CLI displayed a 0.9/s summariser throughput. The dashboard computed approximately 1.912/s from the JTL and test time span. The dashboard/ JTL-derived value is used as the run metric in this report because it directly reflects the total request count and measured time window.

The difference is not evidence of Rokomari load behavior; it is a reporting/time-window difference in a tiny local sample.

## 3. Percentile calculation

The JMeter dashboard fields were used for p50/p95/p99:

- p50: `medianResTime = 18.5 ms`
- p95: `pct2ResTime = 34.0 ms`
- p99: `pct3ResTime = 34.0 ms`

The dashboard documentation labels used for JMeter 5.6.3 are `pct1`, `pct2`, and `pct3`, corresponding to 90th, 95th, and 99th percentiles.

The raw JTL contained exactly two successful individual HTTP request samples:

- 34 ms
- 3 ms

No failed samples were included in the percentile calculation. The data is too small to provide meaningful percentile interpretation. There is no production-load conclusion associated with these values.

The raw JTL `elapsed` field is the JMeter `elapsed` response time. JMeter's `Latency` field is 30 ms and 3 ms for the two requests. JMeter dashboard response-time percentiles in this run reflect the `elapsed` field, not a separate server processing time.

## 4. Per-sample values

| Sampler | Status | Elapsed ms | Latency ms | Connect ms |
|---|---|---:|---:|---:|
| Mock Homepage GET | 200 / success | 34 | 30 | 21 |
| Mock Public Search GET | 200 / success | 3 | 3 | 2 |

The 34 ms elapsed homepage result includes JMeter client-side HTTP timing. It is not Rokomari server processing time.

## 5. Error analysis

The run had zero failed samples and zero assertion failures.

No HTTP 4xx/5xx response, connection failure, timeout, DNS/TLS failure, or redirect was recorded.

No error classification beyond the mock success state is possible.

## 6. Resource limitation

The load-generator environment is a laptop/desktop Windows machine with:

- 8 logical processors
- 7.75 GB RAM
- JMeter heap max 1 GB according to the JMeter log

CPU, RAM, disk, and network utilization were not captured during Run 03. Therefore resource consumption cannot be derived from this run.

A 1-user, 2-request mock run cannot establish:

- JMeter load-generator saturation
- Rokomari capacity
- Rokomari bottlenecks
- Rokomari peak load
- Rokomari throughput

## 7. Dataset suitability

The dataset is a minimal smoke run with:

- 2 requests
- 1 virtual user
- 1 loop
- 1,000 ms think time
- 2.0 seconds JMeter session wall time

It is suitable for:

- JMX parsing validation
- HTTP request configuration validation
- Assertion validation
- JTL generation validation
- dashboard generation validation

It is not suitable for:

- percentile reliability
- capacity analysis
- server-side bottleneck diagnosis
- traffic forecasting
- Rokomari performance comparison

## 8. Failure evidence note

Run 01 and Run 02 are failed setup attempts, not performance samples:

- Run 01: JMeter property argument parsing failed
- Run 02: Java 27/JMeter 5.6.3 Groovy incompatibility

Neither run was included in Run 03 metrics.
