# Run 03 - Successful Local Mock Validation

**Run ID:** run_03
**Date:** 2026-12-07
**Start timestamp:** 17:40:50 GMT+06:00
**End timestamp:** 17:40:52 GMT+06:00
**Target environment:** `LOCAL_MOCK`
**Target host:** `127.0.0.1`
**Target port:** `8080`
**Target scheme:** `http`

## Tooling

- JMeter: Apache JMeter 5.6.3
- Java: Oracle JDK 27 build `27+35-2325`
- VS Code: 1.149.0
- JMeter VS Code extension: `emanuelrico.jmeter-vscode-visualizer` 0.1.1
- Extension execution: **Not used**
- Execution method: official JMeter CLI
- OS: Microsoft Windows 11 Pro
- CPU: 13th Gen Intel Core i3-1315U
- Logical processors: 8
- RAM: 7.75 GB

## Workload

- Virtual users: 1
- Ramp-up: 1 second
- Loop count: 1
- Scheduler duration: 30 seconds
- Think time: 1000 ms
- HTTP methods: GET only
- Requests: 2
- Embedded resources: disabled

## Result

- Total samples: 2
- Successful samples: 2
- Failed samples: 0
- Error rate: 0.00%
- CLI average: 18 ms
- CLI minimum: 3 ms
- CLI maximum: 34 ms
- CLI throughput: 0.9 requests/s

## Evidence

- Raw JTL: `results.jtl`
- JMeter log: `jmeter.log`
- Dashboard: `dashboard/index.html`

## Scope note

This run is evidence for JMeter script validation only. It is not evidence of Rokomari performance.
