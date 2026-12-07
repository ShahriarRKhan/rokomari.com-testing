import json
import platform
from datetime import datetime, timezone
from pathlib import Path


SOURCE_SCENARIO_COUNT = 46


def count_matrix_rows(matrix_path):
    import re

    text = matrix_path.read_text(encoding="utf-8")
    ids = set(re.findall(r"\|\s*(REG|LOG|SRCH|FIL)-(\d{2})\s*\|", text))
    return len(ids)


def build_summary(stats, run_id, environment, duration_seconds):
    passed = len(stats.get("passed", []))
    failed = len(stats.get("failed", []))
    skipped = len(stats.get("skipped", []))
    errors = len(stats.get("error", []))
    deselected = len(stats.get("deselected", []))

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": run_id,
        "target": "https://www.rokomari.com",
        "target_mode": "live-public-non-state-changing",
        "source_scenarios": SOURCE_SCENARIO_COUNT,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "errors": errors,
        "deselected": deselected,
        "total_collected": passed + failed + skipped + errors,
        "duration_seconds": round(duration_seconds, 3),
        "environment": environment,
        "platform": platform.platform(),
        "python": platform.python_version(),
    }


def write_machine_summary(run_directory, summary):
    path = run_directory.results / "summary.json"
    path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return path


def write_human_summary(run_directory, summary):
    lines = [
        "# Automation Run Summary",
        "",
        f"- Run ID: `{summary['run_id']}`",
        f"- Timestamp: `{summary['timestamp_utc']}`",
        f"- Target: `{summary['target']}`",
        f"- Target mode: {summary['target_mode']}",
        f"- Duration: {summary['duration_seconds']} seconds",
        f"- Platform: {summary['platform']}",
        f"- Python: {summary['python']}",
        "",
        "## Results",
        "",
        f"- Source scenarios: {summary['source_scenarios']}",
        f"- Collected tests: {summary['total_collected']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        f"- Skipped: {summary['skipped']}",
        f"- Errors: {summary['errors']}",
        f"- Deselected: {summary['deselected']}",
        "",
        "## Evidence",
        "",
        "- Screenshots: `screenshots/`",
        "- Traces: `traces/`",
        "- Metadata: `run_metadata/`",
        "- Machine summary: `results/summary.json`",
        "- JUnit report: `../../reports/results.xml`",
        "- HTML report: `../../reports/report.html`",
        "",
    ]
    path = run_directory.run_directory / "run_summary.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
