# Phase 4 - Script Validation

**Validation environment:** Local loopback mock
**Mock host:** `127.0.0.1:8080`
**JMeter:** Apache JMeter 5.6.3
**Java:** Oracle JDK 27 build `27+35-2325`
**VS Code:** 1.149.0
**VS Code JMeter extension:** `emanuelrico.jmeter-vscode-visualizer` 0.1.1

## 1. Validation objective

Verify only JMeter and local mock behavior:

- JMX XML syntax
- JMX loading
- property substitution
- loopback HTTP configuration
- response assertions
- timers
- JTL output
- JMeter log output
- official HTML dashboard generation

No Rokomari response time or Rokomari capacity is claimed.

## 2. Validation setup

A local read-only mock was created at:

- `tests/performance/local_mock_server.py`

Routes:

- `GET /` returned `ST421_MOCK_HOME`
- `GET /search?q=Himu` returned `ST421_MOCK_SEARCH`
- Mutating methods returned 405

The server was bound only to `127.0.0.1:8080` and stopped after validation.

## 3. Exact commands

XML parse:

```powershell
python -c "import xml.etree.ElementTree as ET; p=r'tests/performance/rokomari_public_readonly_test.jmx'; ET.parse(p); print('JMX_XML_OK')"
```

Start mock:

```powershell
python tests/performance/local_mock_server.py
```

Successful JMeter run:

```powershell
& "C:\Program Files\apache-jmeter-5.6.3\bin\jmeter.bat" -n -t "tests/performance/rokomari_public_readonly_test.jmx" -l "evidence/task8/run_03/results.jtl" -j "evidence/task8/run_03/jmeter.log" "-Jthread_count=1" "-Jramp_up_seconds=1" "-Jduration_seconds=30" "-Jloop_count=1" "-Jthink_time_ms=1000" "-Jbase_scheme=http" "-Jbase_host=127.0.0.1" "-Jbase_port=8080" "-Jenvironment=LOCAL_MOCK"
```

Dashboard:

```powershell
& "C:\Program Files\apache-jmeter-5.6.3\bin\jmeter.bat" -g "evidence/task8/run_03/results.jtl" -o "evidence/task8/run_03/dashboard"
```

## 4. Failure evidence

### Run 01

The initial CLI invocation used unquoted property arguments and JMeter reported:

```text
An error occurred: Unknown arg: .0.0.1
```

This was a PowerShell/BAT argument-passing failure, not a JMeter target result. Run 01 is preserved in `evidence/task8/run_01/`.

Correction:

- Quote each `-J` property argument.
- Keep the original evidence; do not overwrite it.

### Run 02

The quoted local run reached JMeter but failed to execute the JSR223 Groovy guard:

```text
Unsupported class file major version 71
```

This incompatibility occurred with JMeter 5.6.3 running on Java 27.

Correction:

- Replace the JSR223 Groovy guard with a BeanShell preprocessor.
- Convert fixed UDV values to JMeter property expressions.
- Preserve run 02 evidence in `evidence/task8/run_02/`.

## 5. Successful run

Run 03 completed against the local mock.

| Metric | Observed |
|---|---:|
| Total samples | 2 |
| Successful samples | 2 |
| Failed samples | 0 |
| Error rate | 0.00% |
| Throughput reported by CLI | 0.9 requests/s |
| Average elapsed | 18 ms |
| Minimum elapsed | 3 ms |
| Maximum elapsed | 34 ms |

The throughput and duration came from JMeter’s two-sample CLI summary and are mock-only validation values.

The raw JTL contains:

- `Mock Homepage GET`: HTTP 200, elapsed 34 ms
- `Mock Public Search GET`: HTTP 200, elapsed 3 ms

## 6. Structure validation

The JMX parsed successfully as XML and JMeter loaded the test plan successfully.

Validated components:

- User Defined Variables
- HTTP Header Manager
- HTTP Cookie Manager
- HTTP Request Defaults
- Thread Group
- BeanShell environment/authorization guard
- GET homepage sampler
- GET search sampler
- Response assertions
- Constant timers
- JTL writer

The local run generated an HTML dashboard successfully.

## 7. Remaining limitations

- The mock is not Rokomari.
- The mock response structure is synthetic.
- The run is a smoke validation, not a load test.
- Java 27 compatibility required removal of JSR223/Groovy.
- The JMeter BeanShell guard requires additional controlled validation for staged/production modes.
- The VS Code extension was not used to execute this run; official JMeter CLI performed the execution.
- Rokomari host requests were not sent.

## 8. Phase 4 disposition

Script structure and local mock execution are validated.

No JMeter load test was executed against Rokomari.
