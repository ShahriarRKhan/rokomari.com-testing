# Visualization analysis

Charts are generated from `reports/task4/visualizations/visualization_data.json` by `reports/task4/report_generation/build_task4_report.py`. Historical unknowns are rendered as unknown, never as zero.

1. **Overall execution comparison** — `run_summary_comparison.png`. Shows five preserved historical PASS records against 7 collected/pass in each fresh run. The historical bar is a retained-record count, not the historical aggregate.
2. **Pass/failure rates** — `pass_failure_rate.png`. Shows 5/5 (100%) only among saved historical JSON records, and 7/7 (100%) for each JUnit run; denominators are explicitly different.
3. **Outcome transitions** — `test_outcome_transition.png`. Five PASS→PASS; two UNKNOWN→PASS because no historical metadata was found for REG-07/LOG-01.
4. **Duration** — `execution_duration_comparison.png`. Compares actual Run 1/Run 2 run-summary durations; historical duration is N/A. Run 2 is 43.5% slower. This does not prove a cause.
5. **AI claim status** — `ai_claim_verification_status.png`. Counts four new claims: {"CONFIRMED": 1, "PARTIALLY CONFIRMED": 1, "DISPROVED": 1, "INCONCLUSIVE": 1, "NOT VERIFIED": 0}. These are not historical claim counts.
6. **Failure categories** — `failure_category_distribution.png`. Availability display only: the current pair has zero observed test failures; historical failure totals are unknown. No failure categories are fabricated.
7. **Evidence traceability** — `evidence_traceability.png`. Maps each new claim to cited evidence, verification method, and status.
8. **Historical screenshot discrepancy** — `historical_no_results_evidence.png`. Historical SRCH-10 screenshot shows a product grid although JSON reports PASS; fresh screenshot shows the empty state, using a different query.
9. **Simulated learning exercise** — `simulated_outcomes_learning_exercise.png`. Adds one hypothetical failure, skip, and execution error to each unchanged seven-pass run solely to demonstrate outcome classification. It is not test evidence and must not be reported as observed results.

Each visual has a title, run/evidence labels, units where applicable, and a discussion in the DOCX. Where the source data cannot support a comparison, the chart labels it unknown.
