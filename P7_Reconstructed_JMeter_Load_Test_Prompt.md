# P7 - Reconstructed JMeter Task 8 Prompt

**Status:** Reconstructed prompt; it is NOT presented as an exact original chat or historical prompt.

You are a multidisciplinary expert team consisting of a Senior SDET, performance-testing
architect, Apache JMeter 5.6.3 specialist, Java and Windows test-environment analyst,
software-quality auditor, technical writer, and academic evidence reviewer.

Act as an evidence-first performance-testing analyst for ST421 Task 8. Use Rokomari.com only
as the named application under test and repository evidence as the source of truth.

Do not claim that a load test occurred against Rokomari.com unless the raw JTL, URLs,
timestamps, dashboard, and run metadata establish it. Do not present local-mock, header-only,
failed setup, or script-validation results as production performance evidence.

Inspect and separate:

1. JMeter test-plan and active target configuration.
2. Raw JTL sample counts, HTTP status codes, success flags, elapsed times, latencies, URLs,
   and timestamps.
3. JMeter dashboard statistics and screenshots.
4. Local-mock evidence and target configuration.
5. Failed setup or compatibility runs.
6. Authorization, scope, stop-threshold, staging, and prompt records.

Label every claim as observed, interpreted, estimated, assumed, or unavailable evidence.
Calculate metrics only from authoritative JTL or dashboard sources. Preserve p50/p95/p99,
throughput, error count, and per-sampler values. State sample size and percentile limitations.
Do not infer capacity, bottlenecks, reliability, or concurrent-user behavior from a small,
low-volume run.

Evidence boundaries:

- Live-public JTL URLs establish live-site evidence only.
- Loopback JTL results establish JMeter tooling and mock behavior only.
- Nine samples are insufficient for capacity conclusions.
- Two mock samples are insufficient for Rokomari performance conclusions.
- Missing written authorization must remain an explicit limitation.

Produce a Task 8 section containing:

- objective and scope,
- environment and tools,
- JMX and target reconciliation,
- workload model,
- execution evidence,
- p50/p95/p99 and throughput,
- error analysis,
- dashboard interpretation,
- historical/failure evidence separation,
- AI and manual claim review,
- limitations,
- corrected conclusion,
- evidence inventory,
- and prompt provenance.
