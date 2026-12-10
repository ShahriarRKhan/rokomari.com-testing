# Evidence traceability matrix

| ID | Evidence / claim | Path or relationship | Used for |
|---|---|---|---|
| HIST-001 | Historical environment | automation/evidence/other runs/run_20261206T041216Z/run_metadata/environment.json | OS, Python, base URL, headless |
| HIST-002 | Historical test execution metadata | automation/evidence/other runs/run_20261206T041216Z/run_metadata/*_execution.json | Five outcomes, queries, 503 response records |
| HIST-003 | Historical browser evidence | automation/evidence/other runs/run_20261206T041216Z/screenshots/ and traces/ | Visible SRCH-10 catalogue and recorded browser flows |
| CURR-001 | Run 1 structured result | automation/evidence/run_20261209T122029Z_bdd_architecture/results/junit.xml and summary.json | Counts, test statuses and duration |
| CURR-002 | Run 2 structured result | automation/evidence/run_20261209T123324Z_bdd_architecture_repeat/results/junit.xml and summary.json | Counts, test statuses and duration |
| CURR-003 | Current browser metadata | automation/evidence/run_20261209T122029Z_bdd_architecture/run_metadata/ and automation/evidence/run_20261209T123324Z_bdd_architecture_repeat/run_metadata/ | URLs, console errors and failed responses |
| CURR-004 | Current supplementary evidence | automation/evidence/run_20261209T122029Z_bdd_architecture/logs/, screenshots/, traces/ and corresponding Run 2 folders | Per-test logs, page state and trace context |
| AI-001 | Survey 503 claim | AI-001 → CURR-003 → compare SRCH-10 response/outcome records → DISPROVED (scoped) | Direct-cause hypothesis |
| AI-002 | FIL-15 timing contribution | AI-002 → CURR-001/CURR-002 → compare JUnit durations → CONFIRMED | Largest measured per-test increase |
| AI-003 | Historical catalogue symptom | AI-003 → HIST-002/HIST-003/CURR-003 → compare JSON and screenshots → PARTIALLY CONFIRMED | Historical visual discrepancy; cause unresolved |
| AI-004 | Flake hypothesis | AI-004 → CURR-001/CURR-002/CURR-004 → same inputs/outcomes, two timings → INCONCLUSIVE | No flake observed; sample too small |

Generated file hashes are stored in `automation/evidence/task4/run_20261209T123324Z_bdd_architecture_repeat/metadata/evidence_manifest.json` and `checksums/sha256_manifest.txt`. Historical originals were read-only.
