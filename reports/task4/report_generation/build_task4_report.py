import hashlib
import json
import platform
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[3]
HISTORICAL_ID = "run_20261206T041216Z"
RUN_1_ID = "run_20261209T122029Z_bdd_architecture"
RUN_2_ID = "run_20261209T123324Z_bdd_architecture_repeat"
CURRENT_ID = RUN_2_ID
HISTORICAL = ROOT / "automation" / "evidence" / "other runs" / HISTORICAL_ID
RUN_1 = ROOT / "automation" / "evidence" / RUN_1_ID
RUN_2 = ROOT / "automation" / "evidence" / RUN_2_ID
VISUALS = ROOT / "reports" / "task4" / "visualizations"
REPORTS = ROOT / "reports" / "task4"
DOCS = ROOT / "docs" / "task4"
PACKAGE_ID = CURRENT_ID
PACKAGE = ROOT / "automation" / "evidence" / "task4" / PACKAGE_ID
RUNS = (RUN_1, RUN_2)
RUN_IDS = (RUN_1_ID, RUN_2_ID)
RUNS_DATA = (
    ("REG-07", "test_bdd_reg_07_duplicate_registration_blocked", "Duplicate registration blocked"),
    ("LOG-01", "test_bdd_log_01_login_blocked", "Login blocked without credentials"),
    ("SRCH-01", "test_bdd_srch_01_exact_title", "Exact-title search"),
    ("SRCH-10", "test_bdd_srch_10_no_results", "No-results search"),
    ("FIL-01", "test_bdd_fil_01_author_filter", "Author filter"),
    ("FIL-14", "test_bdd_fil_14_search_filter", "Search and filter"),
    ("FIL-15", "test_bdd_fil_15_filter_pagination", "Filter pagination"),
)
CLAIMS = [
    {
        "id": "AI-001",
        "test_id": "SRCH-10",
        "claim": "A third-party survey-script HTTP 503 caused the no-results check to fail.",
        "evidence": "CURR-003, CURR-004, HIST-002",
        "method": "Compare SRCH-10 JSON/JUnit outcomes and captured response metadata across both fresh runs.",
        "status": "DISPROVED",
        "confidence": "MEDIUM",
        "verification": "The check passed in both fresh runs; Run 1 recorded the 503, while Run 2 did not. This disproves the claim as an explanation of a failure in these runs, not all possible indirect effects.",
    },
    {
        "id": "AI-002",
        "test_id": "FIL-15",
        "claim": "Filter pagination is the largest contributor to the slower second run.",
        "evidence": "CURR-001, CURR-002, CURR-004",
        "method": "Compare JUnit per-test durations and run-summary durations.",
        "status": "CONFIRMED",
        "confidence": "HIGH",
        "verification": "FIL-15 increased by 37.499 seconds, the largest per-test increase and about 59.7% of the 62.839-second run-summary increase. This confirms contribution, not the underlying cause of the extra time.",
    },
    {
        "id": "AI-003",
        "test_id": "SRCH-10",
        "claim": "The historical no-results query was ignored and the page fell back to a catalogue.",
        "evidence": "HIST-002, HIST-003, CURR-003",
        "method": "Compare historical execution JSON and screenshot with the two current screenshots; inspect current feature input and assertion.",
        "status": "PARTIALLY CONFIRMED",
        "confidence": "MEDIUM",
        "verification": "The historical screenshot visibly shows products while its JSON says passed, confirming an evidence/UI discrepancy. The current runs show the empty state for a different query; the underlying historical cause and locator behavior are unresolved.",
    },
    {
        "id": "AI-004",
        "test_id": "SRCH-10 / FIL-15",
        "claim": "Runtime variation demonstrates a one-off timing/network flake.",
        "evidence": "CURR-001, CURR-002, CURR-004",
        "method": "Compare same-selection JUnit outcomes, inputs, and elapsed times across two runs.",
        "status": "INCONCLUSIVE",
        "confidence": "LOW",
        "verification": "All seven tests passed in both runs with the same feature inputs. Runtime changed, but there is no failed assertion or captured timing cause; two runs cannot establish or rule out intermittent behavior.",
    },
]
SIMULATED_CASES = [
    {
        "run": "Run 1",
        "id": "SIM-R1-F-01",
        "outcome": "FAIL",
        "example": "SRCH-10 assertion finds product cards instead of the expected empty state.",
        "verification": "Check the query, URL, locator counts, screenshot, trace, and response metadata. A failed assertion is not automatically an application root cause.",
    },
    {
        "run": "Run 1",
        "id": "SIM-R1-S-01",
        "outcome": "SKIP",
        "example": "FIL-15 is skipped because a declared pagination fixture prerequisite is unavailable.",
        "verification": "Record the explicit skip reason and confirm the prerequisite. A skip is neither a pass nor a failure.",
    },
    {
        "run": "Run 1",
        "id": "SIM-R1-E-01",
        "outcome": "ERROR",
        "example": "The browser-page fixture raises during setup before the test body runs.",
        "verification": "Inspect the setup traceback, browser launch/context logs, and environment. An execution error is distinct from an assertion failure.",
    },
    {
        "run": "Run 2",
        "id": "SIM-R2-F-01",
        "outcome": "FAIL",
        "example": "FIL-14 assertion finds results inconsistent with the selected search and filter.",
        "verification": "Check the selected filter values, resulting URL, visible result set, screenshot, and trace before attributing cause.",
    },
    {
        "run": "Run 2",
        "id": "SIM-R2-S-01",
        "outcome": "SKIP",
        "example": "SRCH-01 is skipped because its documented test-data prerequisite is unavailable.",
        "verification": "Confirm the precondition and retain the skip reason. Do not count this case as passing.",
    },
    {
        "run": "Run 2",
        "id": "SIM-R2-E-01",
        "outcome": "ERROR",
        "example": "The search-page fixture raises while creating a browser context.",
        "verification": "Inspect the fixture traceback and browser/environment logs. The test did not reach its assertion.",
    },
]
SIMULATED_COUNTS = {"passed": 7, "failed": 1, "skipped": 1, "errors": 1, "total": 10}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def parse_run(folder):
    summary = read_json(folder / "results" / "summary.json")
    environment = read_json(folder / "run_metadata" / "environment.json")
    root = ET.parse(folder / "results" / "junit.xml").getroot()
    suite = root.find("testsuite") if root.tag == "testsuites" else root
    tests = {}
    for case in suite.findall("testcase"):
        outcome = "PASS"
        if case.find("failure") is not None or case.find("error") is not None:
            outcome = "FAIL"
        elif case.find("skipped") is not None:
            outcome = "SKIP"
        tests[case.attrib["name"]] = {
            "outcome": outcome,
            "duration_seconds": float(case.attrib.get("time", 0)),
        }
    return {
        "summary": summary,
        "environment": environment,
        "junit_timestamp": suite.attrib.get("timestamp"),
        "junit_duration_seconds": float(suite.attrib.get("time", 0)),
        "tests": tests,
        "exit_code": int((folder / "results" / "pytest_exit_code.txt").read_text().strip()),
    }


def historical_records():
    records = {}
    for path in sorted((HISTORICAL / "run_metadata").glob("*_execution.json")):
        item = read_json(path)
        name = item["test"].split("::")[-1]
        records[name] = item
    return records


def files_for_run(folder):
    paths = []
    for subdir, pattern in (
        ("logs", "*.log"),
        ("results", "junit.xml"),
        ("results", "pytest_report.html"),
        ("results", "summary.json"),
        ("results", "pytest_exit_code.txt"),
        ("run_metadata", "*.json"),
        ("screenshots", "*.png"),
        ("traces", "*.zip"),
    ):
        paths.extend(sorted((folder / subdir).glob(pattern)))
    summary = folder / "run_summary.md"
    if summary.exists():
        paths.append(summary)
    return paths


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


FONT = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def font(size, bold=False):
    try:
        return ImageFont.truetype(FONT_BOLD if bold else FONT, size)
    except OSError:
        return ImageFont.load_default()


def base_chart(title, subtitle, width=1600, height=920):
    image = Image.new("RGB", (width, height), "#f7f9fc")
    draw = ImageDraw.Draw(image)
    draw.text((55, 35), title, font=font(38, True), fill="#17324d")
    draw.text((55, 91), subtitle, font=font(20), fill="#526579")
    return image, draw


def draw_box(draw, xy, fill="#ffffff", outline="#d9e2ec"):
    draw.rounded_rectangle(xy, radius=12, fill=fill, outline=outline, width=2)


def make_charts(runs, hist, rates, claims):
    VISUALS.mkdir(parents=True, exist_ok=True)
    run1, run2 = runs
    outputs = {}

    image, draw = base_chart(
        "Overall execution evidence",
        "Grouped counts: historical labels show retained outcomes; current labels come from JUnit.",
        height=850,
    )
    series = [
        ("Historical", "#708399"),
        ("Run 1", "#3478b8"),
        ("Run 2", "#e89a35"),
    ]
    for i, (label, color) in enumerate(series):
        x = 920 + i * 190
        draw.rounded_rectangle((x, 145, x + 24, 168), radius=4, fill=color)
        draw.text((x + 32, 143), label, font=font(16, True), fill="#526579")
    categories = [
        ("Passed", [5, run1["summary"]["passed"], run2["summary"]["passed"]]),
        ("Failed", [None, run1["summary"]["failed"], run2["summary"]["failed"]]),
        ("Skipped", [None, run1["summary"]["skipped"], run2["summary"]["skipped"]]),
        ("Errors", [None, run1["summary"]["errors"], run2["summary"]["errors"]]),
    ]
    x0, scale, start_y = 350, 88, 210
    for category_index, (category, values) in enumerate(categories):
        y = start_y + category_index * 130
        draw.text((65, y + 22), category, font=font(21, True), fill="#17324d")
        for series_index, ((label, color), value) in enumerate(zip(series, values)):
            bar_y = y + series_index * 29
            if value is None:
                draw.text((x0, bar_y + 3), "UNKNOWN", font=font(16, True), fill="#6b7280")
            elif value == 0:
                draw.line((x0, bar_y, x0, bar_y + 20), fill=color, width=4)
                draw.text((x0 + 9, bar_y + 1), "0", font=font(16, True), fill="#34495e")
            else:
                width = int(value * scale)
                draw.rounded_rectangle((x0, bar_y, x0 + width, bar_y + 21), radius=5, fill=color)
                draw.text((x0 + width + 8, bar_y + 1), str(value), font=font(16, True), fill="#34495e")
    for tick in range(0, 8):
        x = x0 + tick * scale
        draw.line((x, 195, x, 705), fill="#dfe6ed", width=1)
        draw.text((x - 5, 720), str(tick), font=font(15), fill="#526579")
    draw.text((x0 + 180, 752), "Recorded test count (historical aggregate unknown)", font=font(17), fill="#526579")
    draw.text((65, 795), "Historical failure / skip / error totals are UNKNOWN, not zero.", font=font(17, True), fill="#8a520a")
    outputs["run_summary_comparison.png"] = image

    image, draw = base_chart(
        "Pass and failure rates",
        "Pass and failure percentages; skipped cases are excluded from both rates.",
        height=650,
    )
    draw.rounded_rectangle((1110, 145, 1135, 168), radius=4, fill="#2d936c")
    draw.text((1145, 143), "Pass rate", font=font(16), fill="#526579")
    draw.rounded_rectangle((1260, 145, 1285, 168), radius=4, fill="#c54b4b")
    draw.text((1295, 143), "Failure rate", font=font(16), fill="#526579")
    rate_items = [
        ("Historical saved records", rates["historical_retained_rate"], None, "5 saved JSON outcomes; full-run rates unknown"),
        ("Run 1", rates["run1"], 0.0, "7/7 JUnit cases"),
        ("Run 2", rates["run2"], 0.0, "7/7 JUnit cases"),
    ]
    x0, width = 430, 770
    for tick in (0, 50, 100):
        x = x0 + int(width * tick / 100)
        draw.line((x, 185, x, 535), fill="#dfe6ed", width=1)
        draw.text((x - 10, 545), str(tick), font=font(15), fill="#526579")
    for i, (label, pass_rate, fail_rate, note) in enumerate(rate_items):
        y = 205 + i * 112
        draw.text((65, y + 18), label, font=font(19, True), fill="#17324d")
        for offset, rate, color, rate_label in (
            (0, pass_rate, "#2d936c", "PASS"),
            (35, fail_rate, "#c54b4b", "FAIL"),
        ):
            by = y + offset
            draw.text((280, by + 3), rate_label, font=font(14, True), fill="#526579")
            if rate is None:
                draw.text((x0, by + 1), "N/A", font=font(16, True), fill="#6b7280")
                continue
            bar_width = int(width * rate / 100)
            if bar_width:
                draw.rounded_rectangle((x0, by, x0 + bar_width, by + 24), radius=6, fill=color)
            else:
                draw.line((x0, by, x0, by + 24), fill=color, width=4)
            label_x = x0 + bar_width + 8 if rate else x0 + 8
            draw.text((label_x, by + 2), f"{rate:.1f}%", font=font(15, True), fill="#34495e")
        draw.text((x0, y + 73), note, font=font(15), fill="#526579")
    draw.text((x0 + 290, 585), "Rate (%)", font=font(16, True), fill="#526579")
    outputs["pass_failure_rate.png"] = image

    image, draw = base_chart(
        "Test-level outcome transition",
        "Historical → Run 2; only five historical per-test outcomes are retained.",
        height=760,
    )
    for x, label in ((470, "Historical state"), (1040, "Run 2 state")):
        draw.text((x, 165), label, font=font(20, True), fill="#17324d")
    for i, (code, name, description) in enumerate(RUNS_DATA):
        y = 215 + i * 62
        old = "PASS" if name in hist else "UNKNOWN"
        draw.text((75, y + 8), code, font=font(20, True), fill="#17324d")
        for x, text in ((430, old), (1000, "PASS")):
            fill = "#d9f2e6" if text == "PASS" else "#eceff3"
            color = "#176b45" if text == "PASS" else "#5c6773"
            draw_box(draw, (x, y, x + 250, y + 42), fill=fill)
            draw.text((x + 25, y + 7), text, font=font(18, True), fill=color)
        transition = "PASS → PASS" if old == "PASS" else "UNKNOWN → PASS"
        draw.text((750, y + 9), transition, font=font(16), fill="#526579")
    draw.text((75, 675), "Transitions: 5 PASS → PASS; 2 UNKNOWN → PASS. UNKNOWN means missing historical record, not a confirmed new test.", font=font(17, True), fill="#8a520a")
    outputs["test_outcome_transition.png"] = image

    image, draw = base_chart(
        "Execution duration",
        "Recorded run-summary seconds; Dec 6 archive did not preserve a duration.",
        height=580,
    )
    vals = [run1["summary"]["duration_seconds"], run2["summary"]["duration_seconds"]]
    max_value = max(vals)
    for i, (label, value, color) in enumerate((("Run 1", vals[0], "#3478b8"), ("Run 2", vals[1], "#e89a35"))):
        y = 225 + i * 120
        draw.text((100, y + 4), label, font=font(22, True), fill="#17324d")
        width = int(980 * value / max_value)
        draw_box(draw, (330, y, 1310, y + 48), fill="#e8edf2")
        draw.rounded_rectangle((330, y, 330 + width, y + 48), radius=9, fill=color)
        draw.text((330 + width + 15, y + 8), f"{value:.3f} s", font=font(20, True), fill="#17324d")
    draw.rounded_rectangle((1030, 155, 1055, 177), radius=4, fill="#3478b8")
    draw.text((1065, 154), "Run 1", font=font(16), fill="#526579")
    draw.rounded_rectangle((1160, 155, 1185, 177), radius=4, fill="#e89a35")
    draw.text((1195, 154), "Run 2", font=font(16), fill="#526579")
    difference = vals[1] - vals[0]
    draw.text((100, 495), f"Run 2 increase: {difference:.3f} s ({difference / vals[0] * 100:.1f}%). Historical duration: N/A.", font=font(20, True), fill="#8a520a")
    outputs["execution_duration_comparison.png"] = image

    image, draw = base_chart(
        "AI-assisted claim verification status",
        "New hypotheses generated for this audit; these are not historical AI responses.",
        height=650,
    )
    status_order = ["CONFIRMED", "PARTIALLY CONFIRMED", "DISPROVED", "INCONCLUSIVE", "NOT VERIFIED"]
    colors = {"CONFIRMED": "#2d936c", "PARTIALLY CONFIRMED": "#e6a23c", "DISPROVED": "#c54b4b", "INCONCLUSIVE": "#718096", "NOT VERIFIED": "#a7afb8"}
    counts = {status: sum(1 for claim in claims if claim["status"] == status) for status in status_order}
    for i, status in enumerate(status_order):
        y = 175 + i * 82
        draw.text((75, y + 8), status, font=font(18, True), fill="#17324d")
        draw_box(draw, (475, y, 1275, y + 44), fill="#e8edf2")
        count = counts[status]
        if count:
            draw.rounded_rectangle((475, y, 475 + count * 180, y + 44), radius=9, fill=colors[status])
        draw.text((1300, y + 7), str(count), font=font(20, True), fill="#17324d")
    draw.text((75, 600), "Counts refer only to the four explicitly documented new claims; historical claim count is unavailable.", font=font(17), fill="#526579")
    outputs["ai_claim_verification_status.png"] = image

    image, draw = base_chart(
        "Failure-category evidence availability",
        "A classification chart is not possible when failures are absent or historical failure totals are unknown.",
        height=520,
    )
    for i, (label, value, color) in enumerate((
        ("Current runs: observed test failures", "0 / 14 executions", "#2d936c"),
        ("Historical run: failures in saved aggregate", "UNKNOWN", "#718096"),
    )):
        y = 210 + i * 115
        draw.text((80, y), label, font=font(21, True), fill="#17324d")
        draw_box(draw, (780, y - 5, 1440, y + 52), fill="#e8edf2")
        draw.text((805, y + 8), value, font=font(20, True), fill=color)
    draw.text((80, 455), "No assertion / timeout / locator categories were inferred.", font=font(18), fill="#526579")
    outputs["failure_category_distribution.png"] = image

    image, draw = base_chart(
        "Evidence-to-claim traceability",
        "Claim → evidence → verification method → status; paths are listed in the evidence manifest.",
        height=760,
    )
    columns = [(55, "AI claim"), (440, "Evidence"), (845, "Verification"), (1250, "Status")]
    for x, label in columns:
        draw.text((x, 150), label, font=font(18, True), fill="#17324d")
    for i, claim in enumerate(claims):
        y = 200 + i * 128
        draw_box(draw, (45, y, 350, y + 84), fill="#edf4fb")
        draw.text((62, y + 13), claim["id"] + " / " + claim["test_id"], font=font(17, True), fill="#245b85")
        draw_box(draw, (410, y, 740, y + 84), fill="#f3f5f7")
        draw.text((430, y + 28), claim["evidence"], font=font(16), fill="#34495e")
        draw_box(draw, (800, y, 1150, y + 84), fill="#f3f5f7")
        draw.text((820, y + 28), claim["method"][:39] + "...", font=font(14), fill="#34495e")
        draw_box(draw, (1210, y, 1545, y + 84), fill="#d9f2e6" if claim["status"] == "CONFIRMED" else "#fff1d8" if claim["status"] == "PARTIALLY CONFIRMED" else "#eceff3")
        draw.text((1230, y + 28), claim["status"], font=font(14, True), fill="#34495e")
    outputs["evidence_traceability.png"] = image

    old_image = Image.open(HISTORICAL / "screenshots" / "tests_test_bdd_architecture_py__test_bdd_srch_10_no_results_final.png").convert("RGB")
    new_image = Image.open(RUN_2 / "screenshots" / "tests_test_bdd_architecture_py__test_bdd_srch_10_no_results_final.png").convert("RGB")
    pair = Image.new("RGB", (1500, 720), "#f7f9fc")
    pd = ImageDraw.Draw(pair)
    pd.text((35, 18), "Historical SRCH-10: catalogue visible despite JSON PASS", font=font(19, True), fill="#17324d")
    pd.text((790, 18), "Current SRCH-10: empty state, JSON/JUnit PASS", font=font(19, True), fill="#17324d")
    for i, source in enumerate((old_image, new_image)):
        w, h = source.size
        crop = source.crop((int(w * 0.18), int(h * 0.025), int(w * 0.98), int(h * 0.48)))
        crop.thumbnail((690, 650), Image.Resampling.LANCZOS)
        x = 25 + i * 750 + (700 - crop.width) // 2
        pair.paste(crop, (x, 55 + (650 - crop.height) // 2))
    outputs["historical_no_results_evidence.png"] = pair

    image, draw = base_chart(
        "Teaching simulation — not observed results",
        "Observed runs remain 7/7 PASS; synthetic cases are appended only to illustrate reporting and triage.",
        height=800,
    )
    categories = (
        ("Passed", "#2d936c"),
        ("Failed", "#c54b4b"),
        ("Skipped", "#718096"),
        ("Errors", "#e89a35"),
    )
    for i, (label, color) in enumerate(categories):
        x = 530 + i * 235
        draw.rounded_rectangle((x, 145, x + 23, 167), radius=4, fill=color)
        draw.text((x + 31, 143), label, font=font(15, True), fill="#526579")
    actual_rows = [
        ("Run 1 observed", run1["summary"]),
        ("Run 1 + synthetic", SIMULATED_COUNTS),
        ("Run 2 observed", run2["summary"]),
        ("Run 2 + synthetic", SIMULATED_COUNTS),
    ]
    x0, scale = 440, 82
    for i, (label, counts) in enumerate(actual_rows):
        y = 225 + i * 112
        draw.text((65, y + 9), label, font=font(18, True), fill="#17324d")
        x = x0
        for outcome, color in categories:
            count = counts[{"Passed": "passed", "Failed": "failed", "Skipped": "skipped", "Errors": "errors"}[outcome]]
            if count:
                width = count * scale
                draw.rectangle((x, y, x + width, y + 38), fill=color)
                if width >= 35:
                    draw.text((x + width // 2 - 5, y + 8), str(count), font=font(16, True), fill="#ffffff")
                x += width
        draw.text((x + 12, y + 8), str(counts["total_collected"] if "total_collected" in counts else counts["total"]) + " outcomes", font=font(15), fill="#526579")
    for tick in range(0, 11, 2):
        x = x0 + tick * scale
        draw.line((x, 205, x, 660), fill="#dfe6ed", width=1)
        draw.text((x - 5, 675), str(tick), font=font(14), fill="#526579")
    draw.text((65, 735), "SIMULATED ONLY: each teaching row appends 1 fail, 1 skip, and 1 error to the actual 7 passes.", font=font(16, True), fill="#8a520a")
    outputs["simulated_outcomes_learning_exercise.png"] = image

    for name, image in outputs.items():
        image.save(VISUALS / name, format="PNG", optimize=True)
    return outputs


def make_visual_data(run1, run2, hist, rates, claims, hist_env):
    return {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "historical_run_id": HISTORICAL_ID,
        "user_designated_run_ids": [RUN_1_ID, RUN_2_ID],
        "primary_comparison": "Run 1 vs Run 2 as requested in the follow-up; historical archive shown as a limited-evidence reference.",
        "historical": {
            "recorded_test_outcome_count": len(hist),
            "recorded_pass_count": sum(1 for item in hist.values() if item.get("outcome") == "passed"),
            "aggregate_collected": None,
            "failed": None,
            "skipped": None,
            "errors": None,
            "duration_seconds": None,
            "exit_code": None,
            "recorded_pass_rate_percent": rates["historical_retained_rate"],
            "pass_rate_scope": "5 preserved per-test browser JSON outcomes only; not a full-run rate",
        },
        "run_1": {
            "run_id": RUN_1_ID,
            "summary": run1["summary"],
            "junit_duration_seconds": run1["junit_duration_seconds"],
            "junit_tests": run1["tests"],
            "exit_code": run1["exit_code"],
        },
        "run_2": {
            "run_id": RUN_2_ID,
            "summary": run2["summary"],
            "junit_duration_seconds": run2["junit_duration_seconds"],
            "junit_tests": run2["tests"],
            "exit_code": run2["exit_code"],
        },
        "outcome_transitions_historical_to_run2": {
            "PASS_TO_PASS": sum(1 for _, name, _ in RUNS_DATA if name in hist),
            "UNKNOWN_TO_PASS": sum(1 for _, name, _ in RUNS_DATA if name not in hist),
            "unknown_means": "No retained historical execution metadata for that test; execution status is not inferred.",
        },
        "durations_seconds": {
            RUN_1_ID: run1["summary"]["duration_seconds"],
            RUN_2_ID: run2["summary"]["duration_seconds"],
            "historical": None,
        },
        "survey_script_503_browser_test_records": {
            RUN_1_ID: sum(1 for x in run1["metadata"].values() if any(r.get("status") == 503 for r in x.get("failed_responses", []))),
            RUN_2_ID: sum(1 for x in run2["metadata"].values() if any(r.get("status") == 503 for r in x.get("failed_responses", []))),
            "historical": sum(1 for x in hist.values() if any(r.get("status") == 503 for r in x.get("failed_responses", []))),
        },
        "ai_claims": claims,
        "visualization_notes": {
            "failure_categories": "No category distribution is inferable: the two current runs have zero test failures; historical aggregate failures are unavailable.",
            "historical_pass_rate": "Only calculable for the five preserved execution JSON records, not the whole historical run.",
        },
        "learning_exercise": {
            "status": "SIMULATED — NOT OBSERVED IN EITHER RUN",
            "method": "Append three hypothetical cases to each unchanged seven-pass run; do not overwrite or reinterpret actual results.",
            "simulated_cases": SIMULATED_CASES,
            "counts_per_illustrative_run": SIMULATED_COUNTS,
            "all_collected_outcome_percentages": {
                "passed": 70.0,
                "failed": 10.0,
                "skipped": 10.0,
                "errors": 10.0,
            },
            "non_skipped_denominator": 9,
            "non_skipped_pass_percent": 77.8,
            "non_skipped_assertion_failure_percent": 11.1,
            "non_skipped_execution_error_percent": 11.1,
            "combined_unsuccessful_non_skipped_percent": 22.2,
        },
        "historical_environment": hist_env,
    }


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    out.extend("| " + " | ".join(str(cell).replace("|", "\\|").replace("\n", "<br>") for cell in row) + " |" for row in rows)
    return "\n".join(out)


def write_markdown(run1, run2, hist, source_info, visual_data, hashes, created):
    DOCS.mkdir(parents=True, exist_ok=True)
    hist_rows = []
    for code, name, label in RUNS_DATA:
        old = hist.get(name)
        r1 = run1["tests"].get(name, {}).get("outcome", "NOT COLLECTED")
        r2 = run2["tests"].get(name, {}).get("outcome", "NOT COLLECTED")
        hist_result = old.get("outcome", "UNKNOWN") if old else "UNKNOWN"
        hist_rows.append((code, label, hist_result.upper(), r1, r2, "PASS → PASS" if old and r1 == r2 == "PASS" else "UNKNOWN → PASS" if not old and r1 == r2 == "PASS" else "See raw records"))

    docs = {}
    docs["project_and_historical_run_inspection.md"] = f"""# Project and historical-run inspection

**Workspace:** `{ROOT}`  
**Inspection generated:** `{created}`  
**Test module:** `automation/tests/test_bdd_architecture.py`

## What the module validates

The module declares seven pytest-bdd scenarios: REG-07 and LOG-01 are safety-policy guards; SRCH-01 and SRCH-10 exercise public search; FIL-01, FIL-14, and FIL-15 exercise author filtering, search/filter interaction, and filter pagination. The browser cases use Playwright-backed page fixtures and public Rokomari GET navigation. The account cases assert that account mutation/authentication remain disabled; they do not submit credentials or alter accounts.

The test module is not a static architecture-only check: it includes live public browser checks and two safety-policy assertions. The fixtures collect screenshots, Playwright traces, per-test JSON metadata, and logs for browser-backed tests. Pytest configuration writes HTML and JUnit reports.

## Safety and execution evidence

The two named execution folders already exist. No test was executed while generating this report package. The prior user instruction requested two executions; both run IDs are preserved below. This conflicts with the pasted specification's strict single-current-execution requirement, so this package does **not** claim single-run compliance.

## Historical directory inventory

Historical folder: `automation/evidence/other runs/{HISTORICAL_ID}/` (read-only; not modified).

- 1 environment JSON.
- 5 per-test execution JSON records: all state `passed`.
- 5 screenshots and 5 Playwright traces.
- `logs/` and `results/` contain no files.
- No historical JUnit, HTML report, console output, run summary, process exit code, aggregate counts, or duration is available.
- The five JSON test node IDs are from `tests/test_bdd_architecture.py`, but the complete historical selection is unknown.
- Historical SRCH-10 JSON says `passed`, while its screenshot visibly shows a catalogue of books for query `zzzz-no-such-rokomari-book-xyz-2026`; this is an unresolved evidence/oracle discrepancy.
- Historical AI root-cause analysis in this exact folder: **NOT AVAILABLE**. Existing Task 4 claims in other project documents concern `run_1001`/`run_1002`, not this historical folder.

## Comparison method and limits

Primary fresh-run comparison is Run 1 `{RUN_1_ID}` versus Run 2 `{RUN_2_ID}`, as specified in the follow-up. The Dec. 6 archive is a limited historical reference. Five preserved historical JSON outcomes can be compared test-by-test; two current safety checks have no historical record. Historical aggregate metrics are marked unknown rather than inferred from the five surviving browser records.

Current code revision observed during report generation: `{source_info['commit']}`. A run-time commit hash was not recorded, so this hash must not be treated as proof of the revision used by either execution.
"""
    docs["two_run_results_comparison.md"] = f"""# Two-run results comparison

**Run 1:** `{RUN_1_ID}`  
**Run 2:** `{RUN_2_ID}`  
**Historical reference:** `{HISTORICAL_ID}` (incomplete aggregate evidence)

## 5.1 Raw results

{md_table(["Metric", "Run 1", "Run 2", "Change"], [
("Collected", run1["summary"]["total_collected"], run2["summary"]["total_collected"], run2["summary"]["total_collected"]-run1["summary"]["total_collected"]),
("Passed", run1["summary"]["passed"], run2["summary"]["passed"], run2["summary"]["passed"]-run1["summary"]["passed"]),
("Failed", run1["summary"]["failed"], run2["summary"]["failed"], run2["summary"]["failed"]-run1["summary"]["failed"]),
("Skipped", run1["summary"]["skipped"], run2["summary"]["skipped"], run2["summary"]["skipped"]-run1["summary"]["skipped"]),
("Errors", run1["summary"]["errors"], run2["summary"]["errors"], run2["summary"]["errors"]-run1["summary"]["errors"]),
("Pass rate", "100% (7/7)", "100% (7/7)", "0 percentage points"),
("Failure rate", "0% (0/7)", "0% (0/7)", "0 percentage points"),
("Run-summary duration", f"{run1['summary']['duration_seconds']:.3f}s", f"{run2['summary']['duration_seconds']:.3f}s", f"+{run2['summary']['duration_seconds']-run1['summary']['duration_seconds']:.3f}s (+{(run2['summary']['duration_seconds']/run1['summary']['duration_seconds']-1)*100:.1f}%)"),
("JUnit duration", f"{run1['junit_duration_seconds']:.3f}s", f"{run2['junit_duration_seconds']:.3f}s", f"+{run2['junit_duration_seconds']-run1['junit_duration_seconds']:.3f}s"),
("Exit code", run1["exit_code"], run2["exit_code"], "unchanged"),
])}

Rates use executed test cases as the denominator; skipped cases are excluded from passes and failures. Both current runs have zero skipped. Run summary timers and JUnit suite timers differ because their start/end boundaries differ.

## Historical comparison limitations

The archive preserves five passing per-test JSON outcomes, but no aggregate total, failed/skipped/error count, exit code, or duration. Thus the retained-record rate is 5/5 (100%) only for those five saved browser records; a historical full-run pass rate is **unknown**. It is not valid to call the historical run 5/5 tests collected.

{md_table(["Test", "Description", "Historical", "Run 1", "Run 2", "Historical → Run 2"], hist_rows)}

The two `UNKNOWN → PASS` rows mean no historical record was preserved; they do not establish that the tests were absent from the historical execution.

## Findings

- Both fresh executions passed all seven tests with identical test selection and feature inputs.
- The 5/5 retained historical browser outcomes match Run 2 as PASS, but historical aggregate comparability is limited.
- Run 2 took {run2['summary']['duration_seconds']-run1['summary']['duration_seconds']:.3f} seconds longer ({(run2['summary']['duration_seconds']/run1['summary']['duration_seconds']-1)*100:.1f}%). FIL-15 increased from {run1['tests']['test_bdd_fil_15_filter_pagination']['duration_seconds']:.3f}s to {run2['tests']['test_bdd_fil_15_filter_pagination']['duration_seconds']:.3f}s, the largest per-test increase.
- The survey script returned HTTP 503 in {visual_data['survey_script_503_browser_test_records'][RUN_1_ID]}/5 browser metadata records for Run 1 and {visual_data['survey_script_503_browser_test_records'][RUN_2_ID]}/5 for Run 2. SRCH-10 passed in both; Run 2's SRCH-10 metadata did not record a 503.

## Evidence references

Raw JUnit, summaries, screenshots, traces, and logs remain in their original run folders. See `automation/evidence/task4/{PACKAGE_ID}/metadata/evidence_manifest.json` for paths and hashes.
"""
    docs["ai_root_cause_analysis.md"] = f"""# AI root-cause analysis

## Historical AI analysis

**Historical AI root-cause analysis: NOT AVAILABLE** in `{HISTORICAL_ID}`. Existing project Task 4 claims referring to `run_1001` and `run_1002` are not attributed to the specified archive. They are not represented here as historical AI responses.

## New AI-assisted analysis

The following claims were generated for this investigation from the available run evidence. They are not historical AI claims and do not imply that either fresh run failed.

{md_table(["Claim", "Test", "New AI-assisted claim", "Evidence", "Confidence"], [(c["id"], c["test_id"], c["claim"], c["evidence"], c["confidence"]) for c in CLAIMS])}

Claim AI-002 is an observed timing contribution, not a proven application or network root cause. AI-003 describes a historical visual symptom whose cause is unresolved.
"""
    docs["ai_claim_verification.md"] = f"""# AI claim verification

Verification used JUnit, per-test JSON, console logs, screenshots, the current feature and step/page code, and historical artifacts. No additional test execution was performed.

{md_table(["Claim ID", "Test ID", "Evidence examined", "Verification method", "Status", "Confidence", "Student verification"], [(c["id"], c["test_id"], c["evidence"], c["method"], c["status"], c["confidence"], "PENDING STUDENT REVIEW") for c in CLAIMS])}

Interpret status narrowly to the stated evidence. A passing current test does not prove that the historical screenshot discrepancy was transient; timing difference alone does not establish flakiness.
"""
    docs["source_and_environment_difference_analysis.md"] = f"""# Source and environment difference analysis

| Area | Historical evidence | Run 1 / Run 2 | Evidence | Possible impact |
|---|---|---|---|---|
| Test selection | Five browser-test JSON records survive; full collected count unknown | Same seven tests in both JUnit reports | HIST-002; CURR-001; CURR-002 | Historical aggregate comparison is incomplete |
| Test inputs | SRCH-10 term `zzzz-no-such-rokomari-book-xyz-2026` | Both fresh runs use `qzxvNoSuchRokomariBook_84721` | HIST-002; current feature file; CURR-003 | Query-specific UI output cannot be compared as identical input |
| OS / Python | Windows 11; Python 3.14.8 | Windows 11; Python 3.14.8 | HIST-001; current environment JSON | No recorded difference |
| Base URL / headless | `https://www.rokomari.com`; headless true | Same | Environment JSON | No recorded difference |
| Dependencies | Run-time dependency versions absent | Requirements pin pytest 8.4.2, pytest-bdd 8.1.0, pytest-html 4.1.1, Playwright 1.57.0; installed versions measured during audit | requirements file; audit metadata | Historical installed versions cannot be confirmed |
| Browser version | Not recorded | Not recorded in run artifacts | Environment metadata | Browser-level differences cannot be ruled out |
| Source revision | Historical revision unavailable | Run-time commit not recorded; workspace HEAD at audit: `{source_info['commit']}` | Git inspection during audit | Do not attribute behavioral differences to source changes |
| Working-tree status | Not recorded | Existing staged documentation renames were present at inspection; no test-source edits in this task | Git status | Exact run-time status cannot be reconstructed |
| External response | Survey endpoint 503 in all five retained historical browser JSONs | Captured in 5/5 and 4/5 browser metadata records respectively | HIST-002; CURR-003 | Correlation only; no direct causality shown |

**Historical source revision unavailable — code-level comparison is limited.** The current checkout cannot establish which source revision generated the Dec. 6 artifacts.
"""
    docs["visualization_analysis.md"] = f"""# Visualization analysis

Charts are generated from `reports/task4/visualizations/visualization_data.json` by `reports/task4/report_generation/build_task4_report.py`. Historical unknowns are rendered as unknown, never as zero.

1. **Overall execution comparison** — `run_summary_comparison.png`. Shows five preserved historical PASS records against 7 collected/pass in each fresh run. The historical bar is a retained-record count, not the historical aggregate.
2. **Pass/failure rates** — `pass_failure_rate.png`. Shows 5/5 (100%) only among saved historical JSON records, and 7/7 (100%) for each JUnit run; denominators are explicitly different.
3. **Outcome transitions** — `test_outcome_transition.png`. Five PASS→PASS; two UNKNOWN→PASS because no historical metadata was found for REG-07/LOG-01.
4. **Duration** — `execution_duration_comparison.png`. Compares actual Run 1/Run 2 run-summary durations; historical duration is N/A. Run 2 is {(run2['summary']['duration_seconds']/run1['summary']['duration_seconds']-1)*100:.1f}% slower. This does not prove a cause.
5. **AI claim status** — `ai_claim_verification_status.png`. Counts four new claims: {json.dumps({s: sum(c['status']==s for c in CLAIMS) for s in ['CONFIRMED','PARTIALLY CONFIRMED','DISPROVED','INCONCLUSIVE','NOT VERIFIED']})}. These are not historical claim counts.
6. **Failure categories** — `failure_category_distribution.png`. Availability display only: the current pair has zero observed test failures; historical failure totals are unknown. No failure categories are fabricated.
7. **Evidence traceability** — `evidence_traceability.png`. Maps each new claim to cited evidence, verification method, and status.
8. **Historical screenshot discrepancy** — `historical_no_results_evidence.png`. Historical SRCH-10 screenshot shows a product grid although JSON reports PASS; fresh screenshot shows the empty state, using a different query.
9. **Simulated learning exercise** — `simulated_outcomes_learning_exercise.png`. Adds one hypothetical failure, skip, and execution error to each unchanged seven-pass run solely to demonstrate outcome classification. It is not test evidence and must not be reported as observed results.

Each visual has a title, run/evidence labels, units where applicable, and a discussion in the DOCX. Where the source data cannot support a comparison, the chart labels it unknown.
"""
    docs["evidence_traceability_matrix.md"] = f"""# Evidence traceability matrix

{md_table(["ID", "Evidence / claim", "Path or relationship", "Used for"], [
("HIST-001", "Historical environment", f"automation/evidence/other runs/{HISTORICAL_ID}/run_metadata/environment.json", "OS, Python, base URL, headless"),
("HIST-002", "Historical test execution metadata", f"automation/evidence/other runs/{HISTORICAL_ID}/run_metadata/*_execution.json", "Five outcomes, queries, 503 response records"),
("HIST-003", "Historical browser evidence", f"automation/evidence/other runs/{HISTORICAL_ID}/screenshots/ and traces/", "Visible SRCH-10 catalogue and recorded browser flows"),
("CURR-001", "Run 1 structured result", f"automation/evidence/{RUN_1_ID}/results/junit.xml and summary.json", "Counts, test statuses and duration"),
("CURR-002", "Run 2 structured result", f"automation/evidence/{RUN_2_ID}/results/junit.xml and summary.json", "Counts, test statuses and duration"),
("CURR-003", "Current browser metadata", f"automation/evidence/{RUN_1_ID}/run_metadata/ and automation/evidence/{RUN_2_ID}/run_metadata/", "URLs, console errors and failed responses"),
("CURR-004", "Current supplementary evidence", f"automation/evidence/{RUN_1_ID}/logs/, screenshots/, traces/ and corresponding Run 2 folders", "Per-test logs, page state and trace context"),
("AI-001", "Survey 503 claim", "AI-001 → CURR-003 → compare SRCH-10 response/outcome records → DISPROVED (scoped)", "Direct-cause hypothesis"),
("AI-002", "FIL-15 timing contribution", "AI-002 → CURR-001/CURR-002 → compare JUnit durations → CONFIRMED", "Largest measured per-test increase"),
("AI-003", "Historical catalogue symptom", "AI-003 → HIST-002/HIST-003/CURR-003 → compare JSON and screenshots → PARTIALLY CONFIRMED", "Historical visual discrepancy; cause unresolved"),
("AI-004", "Flake hypothesis", "AI-004 → CURR-001/CURR-002/CURR-004 → same inputs/outcomes, two timings → INCONCLUSIVE", "No flake observed; sample too small"),
])}

Generated file hashes are stored in `automation/evidence/task4/{PACKAGE_ID}/metadata/evidence_manifest.json` and `checksums/sha256_manifest.txt`. Historical originals were read-only.
"""
    for filename, text in docs.items():
        (DOCS / filename).write_text(text, encoding="utf-8")
    return docs


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for element in (begin, instr, separate, text, end):
        run._r.append(element)


def shade(cell, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shd)


def add_table(doc, headers, rows, font_size=8):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = 1
    for index, value in enumerate(headers):
        table.rows[0].cells[index].text = str(value)
    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = str(value)
    for row_index, row in enumerate(table.rows):
        for cell in row.cells:
            cell.vertical_alignment = 1
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(font_size)
            if row_index == 0:
                shade(cell, "17324D")
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
    return table


def add_figure(doc, filename, caption, interpretation):
    path = VISUALS / filename
    doc.add_picture(str(path), width=Inches(6.7))
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(caption)
    run.bold = True
    doc.add_paragraph(interpretation)


def create_docx(run1, run2, hist, rates, source_info, hist_env, created, raw_lines, console_excerpts):
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)
    for name, size, color in (
        ("Normal", 9, "263746"),
        ("Title", 24, "17324D"),
        ("Heading 1", 16, "17324D"),
        ("Heading 2", 12, "21618C"),
    ):
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        if name != "Normal":
            style.font.bold = True
    section.header.paragraphs[0].text = "DAFFODIL INTERNATIONAL UNIVERSITY | ST421"
    section.header.paragraphs[0].style = "Caption"
    add_page_number(section.footer.paragraphs[0])

    cover = doc.add_paragraph()
    cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover.paragraph_format.space_before = Pt(110)
    run = cover.add_run("DAFFODIL INTERNATIONAL UNIVERSITY")
    run.bold = True
    run.font.size = Pt(17)
    doc.add_paragraph("ST421 — Testing with Generative AI", style="Subtitle").alignment = WD_ALIGN_PARAGRAPH.CENTER
    title = doc.add_paragraph("Task 4 — Test Result Analysis", style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for line in (
        "Application Under Test: Rokomari.com",
        f"Historical Run: {HISTORICAL_ID}",
        f"Run 1: {RUN_1_ID}",
        f"Run 2: {RUN_2_ID}",
        f"Report generated: {created}",
    ):
        p = doc.add_paragraph(line)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()

    doc.add_heading("Contents", level=1)
    for item in (
        "5.1 Raw results of 2 runs",
        "5.2 AI analysis and my verification",
        "5.3 Test Summary Report",
        "Appendix A — Exact commands",
        "Appendix B — Run metadata",
        "Appendix C — Evidence inventory",
        "Appendix D — AI claim verification",
        "Appendix E — Visualization methodology",
        "Appendix F — Missing evidence and limitations",
        "Appendix G — Simulated learning exercise (not actual evidence)",
    ):
        doc.add_paragraph(item, style="List Number")
    doc.add_page_break()

    doc.add_heading("5 | Task 4 — Test Result Analysis", level=1)
    doc.add_paragraph(
        "This analysis uses the two pre-existing fresh executions identified by the user, and treats the Dec. 6 folder as the historical reference required by the assignment. No tests were rerun during report generation. The execution count is two fresh runs, so the pasted prompt's strict exactly-one-current-run criterion is not met; the runs are reported as they actually occurred."
    )
    doc.add_heading("5.1 | Raw results of 2 runs", level=1)
    doc.add_paragraph(
        "The historical directory preserves five browser-test execution records but not its aggregate pytest output. Run 1 and Run 2 each have JUnit and JSON summaries for seven tests. Summary and JUnit durations use different timer boundaries and are both shown."
    )
    hist_pass = sum(1 for item in hist.values() if item.get("outcome") == "passed")
    table_a = [
        ("Total collected", "UNKNOWN (no JUnit/summary)", "7", "7", "Fresh-run counts unchanged"),
        ("Passed", f"{hist_pass} preserved outcomes", "7", "7", "Historical aggregate unknown"),
        ("Failed", "UNKNOWN", "0", "0", "No current failures"),
        ("Skipped", "UNKNOWN", "0", "0", "Historical aggregate unknown"),
        ("Errors", "UNKNOWN", "0", "0", "Historical aggregate unknown"),
        ("Pass rate", "100% of 5 retained outcomes only", "100% (7/7)", "100% (7/7)", "Historical full-run rate unknown"),
        ("Failure rate", "UNKNOWN", "0% (0/7)", "0% (0/7)", "Historical denominator unavailable"),
        ("Duration", "NOT RECORDED", f"{run1['summary']['duration_seconds']:.3f}s", f"{run2['summary']['duration_seconds']:.3f}s", f"Run 2 +{run2['summary']['duration_seconds']-run1['summary']['duration_seconds']:.3f}s"),
        ("Exit code", "NOT RECORDED", str(run1["exit_code"]), str(run2["exit_code"]), "Current exits are 0"),
    ]
    doc.add_paragraph("Table A — Two-run and historical summary")
    add_table(doc, ("Metric", "Historical Dec. 6", "Run 1", "Run 2", "Difference / note"), table_a, 7)
    doc.add_paragraph(
        "Pass rate is passes divided by known executed cases; skipped cases are not passes. Historical 5/5 is limited to five saved JSON records and must not be generalized to the whole run."
    )
    doc.add_paragraph("Raw pytest terminal excerpts (preserved in each run's combined console log):")
    for run_id, excerpt in zip(RUN_IDS, console_excerpts):
        doc.add_paragraph(f"{run_id}: {excerpt}")
    outcome_rows = []
    for code, name, label in RUNS_DATA:
        old = hist.get(name)
        old_result = old.get("outcome", "UNKNOWN").upper() if old else "UNKNOWN"
        one = run1["tests"][name]["outcome"]
        two = run2["tests"][name]["outcome"]
        transition = "PASS → PASS" if old and one == two == "PASS" else "UNKNOWN → PASS"
        outcome_rows.append((code, label, old_result, one, two, transition))
    doc.add_paragraph("Table B — Test-level outcome comparison")
    add_table(doc, ("Test ID", "Name", "Historical", "Run 1", "Run 2", "Change"), outcome_rows, 7)
    doc.add_paragraph(
        "SRCH-10 input comparison: the historical execution used "
        "zzzz-no-such-rokomari-book-xyz-2026; both current executions used "
        "qzxvNoSuchRokomariBook_84721. The inputs differ, so the historical "
        "screenshot and current empty-state result are not an identical-input comparison."
    )

    add_figure(
        doc,
        "run_summary_comparison.png",
        "Figure 1 — Preserved overall execution outcomes",
        "Five historical PASS results are preserved, but the historical aggregate denominator and other statuses are missing. Run 1 and Run 2 each have seven collected and seven passing tests. The historical bar is not a total-run comparison.",
    )
    add_figure(
        doc,
        "pass_failure_rate.png",
        "Figure 2 — Pass-rate comparison with denominator caveat",
        "The current runs have 100% pass rate (7/7). The historical 100% applies only to its five surviving outcome records; the actual historical run-wide pass rate is unknown.",
    )
    add_figure(
        doc,
        "test_outcome_transition.png",
        "Figure 3 — Historical-to-current outcome transition",
        "Five recorded browser tests transition PASS→PASS. REG-07 and LOG-01 are UNKNOWN→PASS because the archive has no saved result for them; missing evidence is not treated as a failed or newly added test.",
    )
    add_figure(
        doc,
        "execution_duration_comparison.png",
        "Figure 4 — Fresh-run duration comparison",
        f"Run 2 duration increased by {run2['summary']['duration_seconds']-run1['summary']['duration_seconds']:.3f}s ({(run2['summary']['duration_seconds']/run1['summary']['duration_seconds']-1)*100:.1f}%). The Dec. 6 duration was not preserved. This difference is descriptive, not proof of a performance cause.",
    )
    add_figure(
        doc,
        "historical_no_results_evidence.png",
        "Figure 5 — Historical SRCH-10 screenshot versus current screenshot",
        "The historical screenshot shows product cards although its metadata reports PASS. The current screenshot shows the empty state. Inputs differ, and historical assertion output is absent, so the exact cause remains unresolved.",
    )

    doc.add_heading("5.2 | AI analysis and my verification", level=1)
    doc.add_paragraph("Historical AI root-cause analysis: NOT AVAILABLE in the specified historical run directory. The old prompt/response is not present. Existing project claims about run_1001/run_1002 are a different run pair and are not represented as historical AI claims here.")
    doc.add_paragraph("New AI-assisted analysis generated for this investigation — not the historical AI response. Claims are limited to observable changes and discrepancies in the supplied evidence.")
    claim_table = [(c["id"], c["test_id"], c["claim"], c["evidence"], c["confidence"]) for c in CLAIMS]
    doc.add_paragraph("Table C — New AI root-cause / change analysis")
    add_table(doc, ("Claim ID", "Test ID", "AI explanation", "Evidence", "Confidence"), claim_table, 7)
    verify_rows = [(c["id"], c["claim"], c["evidence"], c["method"], c["status"], "PENDING STUDENT REVIEW") for c in CLAIMS]
    doc.add_paragraph("Table D — AI claim verification")
    add_table(doc, ("Claim ID", "AI claim", "Evidence", "Method", "Status", "Student decision"), verify_rows, 6)
    add_figure(
        doc,
        "ai_claim_verification_status.png",
        "Figure 6 — Verification status for four new claims",
        "The chart counts only new hypotheses generated here: one confirmed measured contribution, one partially confirmed historical symptom, one disproved direct-cause claim for these runs, and one inconclusive flake hypothesis. Student decisions remain pending.",
    )
    add_figure(
        doc,
        "evidence_traceability.png",
        "Figure 7 — AI claim-to-evidence traceability",
        "Each claim links to named evidence IDs, a verification method, and a scoped status. The historical screenshot discrepancy is not promoted to a proven root cause.",
    )
    doc.add_paragraph("Table E — Corrective action register")
    add_table(
        doc,
        ("Action ID", "Finding", "Recommended action", "Priority", "Evidence", "Implementation status"),
        [
            ("FIX-001", "Historical SRCH-10 screenshot contradicts saved PASS metadata", "Preserve locator counts and matching hrefs/text in per-test logs; inspect the original trace/source revision before changing assertions.", "High", "HIST-002, HIST-003", "NOT IMPLEMENTED"),
            ("FIX-002", "Run-level metadata is incomplete", "Capture exact invocation, separate stdout/stderr, process timestamps, commit, browser/dependency versions, and a manifest/checksum at execution time.", "High", "HIST-001, CURR-001, CURR-002", "NOT IMPLEMENTED"),
            ("FIX-003", "FIL-15 varies substantially in elapsed time", "Track repeated authorized CI timings and browser trace waits before assigning a performance cause.", "Medium", "CURR-001, CURR-002", "NOT IMPLEMENTED"),
            ("FIX-004", "Gherkin emits positional maxsplit deprecation warnings", "Plan a compatible dependency upgrade and verify in a separate approved test task.", "Low", "Current console logs", "NOT IMPLEMENTED"),
        ],
        6,
    )

    doc.add_heading("5.3 | Test Summary Report", level=1)
    doc.add_paragraph("Objective: verify selected public-search, filtering, and account-safety scenarios in the existing pytest-bdd/Playwright project.")
    doc.add_paragraph("Scope: seven BDD tests per fresh run; five browser tests plus two production-safety policy checks. This is 7 of the 46 scenarios reported by the project utility and is not full-suite or full-application validation.")
    doc.add_paragraph(f"Environment: Windows 11, Python 3.14.8, headless Chromium configuration, target https://www.rokomari.com. Browser binary version was not captured in run artifacts. Both runs passed 7/7 with exit code 0; each produced 14 Gherkin deprecation warnings.")
    doc.add_paragraph("Key findings: the same current query and expected empty state passed twice; a survey-script 503 was captured in 5/5 browser records in Run 1 and 4/5 in Run 2, with no corresponding test failure; FIL-15 is the largest measured contributor to the run-duration increase.")
    doc.add_paragraph("Verified root causes: no application root cause is established. The specific claim that the survey 503 caused a current SRCH-10 failure is disproved for these runs. The historical catalogue screenshot symptom is partially confirmed, but its underlying cause is inconclusive.")
    doc.add_paragraph("Overall conclusion: PASS for the selected tests in both current runs. The historical archive is incomplete, and its SRCH-10 screenshot/metadata contradiction remains unresolved. This result does not establish that Rokomari.com is defect-free.")
    add_figure(
        doc,
        "failure_category_distribution.png",
        "Figure 8 — Failure-category evidence availability",
        "The current runs had zero test failures, so no failure categories can be classified. The historical failure total is unknown; it is not shown as zero.",
    )
    doc.add_paragraph("Execution-rule limitation: two current runs were provided and analyzed as requested in the follow-up; the pasted specification calls for exactly one current run. No additional execution was performed for this report.")

    doc.add_heading("Appendix A — Exact commands", level=1)
    doc.add_paragraph("Run 1 command and PowerShell wrapper:")
    doc.add_paragraph(raw_lines[0])
    doc.add_paragraph("Run 2 command and PowerShell wrapper:")
    doc.add_paragraph(raw_lines[1])
    doc.add_paragraph("Working directory for both: automation/. RUN_ID was set separately per execution. The wrapper merged stderr into the captured console stream; separate stdout/stderr files were not created.")
    doc.add_heading("Appendix B — Run metadata", level=1)
    add_table(
        doc,
        ("Field", "Historical", "Run 1", "Run 2"),
        [
            ("OS", hist_env.get("platform", "NOT RECORDED"), run1["environment"]["platform"], run2["environment"]["platform"]),
            ("Python", hist_env.get("python", "NOT RECORDED"), run1["environment"]["python"], run2["environment"]["python"]),
            ("Base URL", hist_env.get("base_url", "NOT RECORDED"), run1["environment"].get("base_url"), run2["environment"].get("base_url")),
            ("Headless", hist_env.get("headless", "NOT RECORDED"), run1["environment"].get("headless"), run2["environment"].get("headless")),
            ("Environment capture timestamp (UTC)", hist_env.get("timestamp_utc", "NOT RECORDED"), run1["environment"].get("timestamp_utc"), run2["environment"].get("timestamp_utc")),
            ("JUnit suite timestamp", "NOT RECORDED", run1["junit_timestamp"], run2["junit_timestamp"]),
            ("Summary finish timestamp (UTC)", "NOT RECORDED", run1["summary"].get("timestamp_utc"), run2["summary"].get("timestamp_utc")),
            ("Browser version", "NOT RECORDED", "NOT RECORDED", "NOT RECORDED"),
            ("Run-time Git revision", "NOT RECORDED", "NOT RECORDED", "NOT RECORDED"),
            ("Current checkout at report generation", "N/A", source_info["commit"], source_info["commit"]),
        ],
        7,
    )
    doc.add_heading("Appendix C — Evidence inventory", level=1)
    doc.add_paragraph("Historical: 1 environment JSON, 5 execution JSONs, 5 screenshots, 5 traces; no files in logs/ or results/.")
    doc.add_paragraph("Each current run: 1 JUnit XML, 1 HTML report, 1 summary JSON, 1 exit-code file, 1 environment JSON, 5 per-test execution JSONs, 5 screenshots, 5 traces, 5 per-test logs, and 1 combined pytest console log.")
    doc.add_paragraph(f"Full path/hash list: automation/evidence/task4/{PACKAGE_ID}/metadata/evidence_manifest.json")
    doc.add_heading("Appendix D — AI root-cause verification table", level=1)
    doc.add_paragraph("See Table D. The Student decision field remains PENDING STUDENT REVIEW for every claim.")
    doc.add_heading("Appendix E — Visualization methodology", level=1)
    doc.add_paragraph("Charts are 2D PNGs generated with Pillow from parsed JUnit XML, run summary JSON, and per-test execution JSON. Source data is reports/task4/visualizations/visualization_data.json. Unknown historical counts are represented as N/A/UNKNOWN. Historical pass percentage is restricted to the five saved JSON records.")
    doc.add_heading("Appendix F — Missing evidence and limitations", level=1)
    for item in (
        "Historical JUnit/HTML/console output, aggregate counts, exit code, and duration are unavailable.",
        "Historical AI prompt/response and run-time source revision are unavailable.",
        "Historical selection may not include the two account-safety tests; missing metadata cannot establish that they were not collected.",
        "Separate stdout/stderr, exact process start/end timestamps, browser version, and run-time dependency inventory were not captured for the two fresh executions.",
        "A strict exactly-one-current-run requirement cannot be satisfied retroactively: two runs were already executed at the user's explicit direction.",
        "No student verification decisions are invented; all remain pending.",
        "Appendix G and its chart contain simulated teaching cases only; none of those outcomes occurred in or changes the actual runs.",
    ):
        doc.add_paragraph(item, style="List Bullet")

    doc.add_heading("Appendix G — Simulated learning exercise (not actual evidence)", level=1)
    warning = doc.add_paragraph()
    warning_run = warning.add_run("SIMULATED TEACHING DATA — NOT OBSERVED IN RUN 1 OR RUN 2.")
    warning_run.bold = True
    warning_run.font.color.rgb = RGBColor(180, 55, 45)
    doc.add_paragraph(
        "The verified results remain 7 passed, 0 failed, 0 skipped, and 0 errors in each run. "
        "For practice only, this exercise appends three hypothetical cases to each run's seven "
        "passes, yielding an illustrative 10 outcomes: 7 pass, 1 fail, 1 skip, and 1 error. "
        "These examples are not copied from the raw evidence, are not additional test executions, "
        "and must never be cited as actual findings."
    )
    add_table(
        doc,
        ("Illustrative case", "Hypothetical symptom", "What to verify / learning point"),
        [
            (f"{case['run']} / {case['id']} / {case['outcome']}", case["example"], case["verification"])
            for case in SIMULATED_CASES
        ],
        7,
    )
    doc.add_paragraph(
        "How to read the example: across all 10 collected outcomes, pass/fail/skip/error are "
        "70%/10%/10%/10%. If skipped cases are excluded, the denominator is 9: passes are "
        "7/9 (77.8%), assertion failures 1/9 (11.1%), and execution errors 1/9 (11.1%). "
        "Combining assertion failures and errors gives 2/9 (22.2%) unsuccessful non-skipped "
        "outcomes, but keep the categories separate for diagnosis. A skip is not a pass; an "
        "error indicates execution/setup trouble and does not by itself prove a product defect."
    )
    add_figure(
        doc,
        "simulated_outcomes_learning_exercise.png",
        "Figure 9 — Synthetic outcome counts for learning only",
        "Green actual pass bars remain the observed 7/7 results. The appended red, gray, and orange segments are hypothetical fail, skip, and error cases, visibly labeled as simulation; they do not alter the report's measured results.",
    )

    path = REPORTS / f"ST421_Task4_Test_Result_Analysis_{CURRENT_ID}.docx"
    doc.save(path)
    return path


def main():
    for path in (HISTORICAL, RUN_1, RUN_2):
        if not path.is_dir():
            raise FileNotFoundError(path)
    VISUALS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    PACKAGE.mkdir(parents=True, exist_ok=True)
    metadata_dir = PACKAGE / "metadata"
    checksums_dir = PACKAGE / "checksums"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    checksums_dir.mkdir(parents=True, exist_ok=True)

    run1 = parse_run(RUN_1)
    run2 = parse_run(RUN_2)
    hist = historical_records()
    hist_env = read_json(HISTORICAL / "run_metadata" / "environment.json")
    for run, folder in zip((run1, run2), RUNS):
        run["metadata"] = {
            item["test"].split("::")[-1]: item
            for item in (read_json(p) for p in (folder / "run_metadata").glob("*_execution.json"))
        }
    for run in (run1, run2):
        if len(run["tests"]) != 7 or run["summary"]["failed"] != 0:
            raise ValueError(f"Unexpected result count for {run['summary']['run_id']}")

    rates = {
        "historical_retained_rate": 100.0 if hist and all(x.get("outcome") == "passed" for x in hist.values()) else None,
        "run1": run1["summary"]["passed"] / run1["summary"]["total_collected"] * 100,
        "run2": run2["summary"]["passed"] / run2["summary"]["total_collected"] * 100,
    }
    created = datetime.now(timezone.utc).isoformat()
    visual_data = make_visual_data(run1, run2, hist, rates, CLAIMS, hist_env)
    make_charts((run1, run2), hist, rates, CLAIMS)
    (VISUALS / "visualization_data.json").write_text(json.dumps(visual_data, ensure_ascii=False, indent=2), encoding="utf-8")

    try:
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
        git_status = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).splitlines()
    except (OSError, subprocess.CalledProcessError):
        commit, git_status = "NOT AVAILABLE", []
    source_info = {"commit": commit, "working_tree_status_at_report_generation": git_status}

    run_commands = []
    for run_id, folder in zip(RUN_IDS, RUNS):
        run_commands.append(
            "Set-Location '"
            + str(ROOT / "automation")
            + "'; $env:RUN_ID='"
            + run_id
            + "'; python -m pytest tests/test_bdd_architecture.py -q -o addopts= "
            + '--html="'
            + str(folder / "results" / "pytest_report.html")
            + '" --self-contained-html --junitxml="'
            + str(folder / "results" / "junit.xml")
            + '" 2>&1 | Tee-Object -FilePath "'
            + str(folder / "logs" / "pytest_console.log")
            + '"'
        )
    write_markdown(run1, run2, hist, source_info, visual_data, {}, created)

    console_excerpts = []
    for folder in RUNS:
        console_bytes = (folder / "logs" / "pytest_console.log").read_bytes()
        encoding = "utf-16" if console_bytes.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        console_lines = console_bytes.decode(encoding, errors="replace").splitlines()
        excerpt = next(
            (line.strip() for line in reversed(console_lines) if "passed" in line and "warning" in line),
            "NOT CAPTURED",
        )
        console_excerpts.append(excerpt)
    docx_path = create_docx(
        run1, run2, hist, rates, source_info, hist_env, created, run_commands, console_excerpts
    )
    markdown_report = REPORTS / f"ST421_Task4_Test_Result_Analysis_{CURRENT_ID}.md"
    markdown_report.write_text(
        "# ST421 Task 4 — Test Result Analysis\n\n"
        "The detailed report is the accompanying DOCX. It compares both user-designated current runs, includes the limited Dec. 6 historical evidence, labels missing aggregates as unknown, and documents the one-run prompt conflict.\n\n"
        f"- DOCX: `{docx_path.relative_to(ROOT)}`\n"
        f"- Supporting analysis: `{(DOCS / 'two_run_results_comparison.md').relative_to(ROOT)}`\n"
        f"- Visualizations and data: `{VISUALS.relative_to(ROOT)}`\n",
        encoding="utf-8",
    )

    generated = [
        *[p for p in DOCS.glob("*.md")],
        *[p for p in VISUALS.iterdir() if p.is_file()],
        docx_path,
        markdown_report,
        Path(__file__),
    ]
    evidence = []
    for run_id, folder in ((HISTORICAL_ID, HISTORICAL), (RUN_1_ID, RUN_1), (RUN_2_ID, RUN_2)):
        for path in files_for_run(folder):
            evidence.append({
                "run_id": run_id,
                "original_filename": path.name,
                "stored_path": str(path.relative_to(ROOT)),
                "type": path.parent.name,
                "sha256": sha256(path),
                "collection_time": "See source metadata; exact per-file collection time not always recorded",
            })
    for path in generated:
        evidence.append({
            "run_id": PACKAGE_ID,
            "original_filename": path.name,
            "stored_path": str(path.relative_to(ROOT)),
            "type": "generated_analysis",
            "sha256": sha256(path),
            "collection_time": created,
        })

    manifest = {
        "analysis_package_id": PACKAGE_ID,
        "generated_at_utc": created,
        "workspace_root": str(ROOT),
        "test_module": "automation/tests/test_bdd_architecture.py",
        "historical_run_id": HISTORICAL_ID,
        "user_designated_current_runs": [RUN_1_ID, RUN_2_ID],
        "actual_fresh_test_execution_count": 2,
        "pasted_prompt_exactly_one_execution_compliant": False,
        "reason": "Two existing executions were supplied by the user. No test was rerun to prepare this report.",
        "execution_metadata": [
            {
                "run_id": run_id,
                "working_directory": str(ROOT / "automation"),
                "command": command,
                "pytest_junit_timestamp": run["junit_timestamp"],
                "pytest_junit_duration_seconds": run["junit_duration_seconds"],
                "summary_timestamp_utc": run["summary"]["timestamp_utc"],
                "summary_duration_seconds": run["summary"]["duration_seconds"],
                "exit_code": run["exit_code"],
                "stdout_stderr": "Combined in logs/pytest_console.log; separate streams not captured.",
                "process_start_end": "Exact wrapper start/end timestamps not captured; see JUnit timestamp and summary metadata.",
                "python": run["environment"].get("python"),
                "platform": run["environment"].get("platform"),
                "base_url": run["environment"].get("base_url"),
                "headless": run["environment"].get("headless"),
                "browser_version": "NOT RECORDED",
                "git_revision_at_execution": "NOT RECORDED",
                "test_counts": run["summary"],
                "dependencies_at_report_generation": {
                    "pytest": "8.4.2",
                    "pytest-bdd": "8.1.0",
                    "pytest-html": "4.1.1",
                    "playwright": "1.57.0",
                    "python-docx": "1.2.0",
                    "Pillow": "13.0.0",
                    "note": "Versions checked while generating this report, not captured at test execution.",
                },
            }
            for run_id, command, run in zip(RUN_IDS, run_commands, (run1, run2))
        ],
        "current_checkout_at_generation": source_info,
        "historical_aggregate": {
            "recorded_test_outcomes": len(hist),
            "recorded_passes": sum(1 for value in hist.values() if value.get("outcome") == "passed"),
            "total_collected": None,
            "failed": None,
            "skipped": None,
            "errors": None,
            "duration_seconds": None,
            "exit_code": None,
            "ai_root_cause_analysis": "NOT AVAILABLE",
        },
        "evidence": evidence,
    }
    manifest_path = metadata_dir / "evidence_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    run_metadata_path = metadata_dir / "run_metadata.json"
    run_metadata_path.write_text(json.dumps({
        "analysis_package_id": PACKAGE_ID,
        "generated_at_utc": created,
        "project_path": str(ROOT),
        "test_module": "automation/tests/test_bdd_architecture.py",
        "historical_run_id": HISTORICAL_ID,
        "current_run_ids": list(RUN_IDS),
        "note": "This metadata describes report generation and references existing test runs; it is not evidence of a new test execution.",
        "python_at_report_generation": platform.python_version(),
        "operating_system_at_report_generation": platform.platform(),
        "commit_at_report_generation": commit,
        "working_tree_status_at_report_generation": git_status,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    checksum_lines = [f"{item['sha256']}  {item['stored_path']}" for item in evidence]
    checksum_lines.extend([
        f"{sha256(manifest_path)}  {manifest_path.relative_to(ROOT)}",
        f"{sha256(run_metadata_path)}  {run_metadata_path.relative_to(ROOT)}",
    ])
    (checksums_dir / "sha256_manifest.txt").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")

    # Validate that the delivered DOCX opens and includes required sections, tables, figures, and IDs.
    verified = Document(docx_path)
    all_text = "\n".join(
        [p.text for p in verified.paragraphs]
        + [cell.text for table in verified.tables for row in table.rows for cell in row.cells]
    )
    for required in ("5.1 | Raw results of 2 runs", "5.2 | AI analysis and my verification", "5.3 | Test Summary Report", "Appendix G", "SIMULATED TEACHING DATA — NOT OBSERVED IN RUN 1 OR RUN 2", HISTORICAL_ID, RUN_1_ID, RUN_2_ID, "PENDING STUDENT REVIEW"):
        if required not in all_text:
            raise ValueError(f"Missing report content: {required}")
    if len(verified.tables) < 5 or len(verified.inline_shapes) < 8:
        raise ValueError("DOCX is missing required tables or figures")

    generation_metadata = {
        "generated_at_utc": created,
        "generator": str(Path(__file__).relative_to(ROOT)),
        "report": str(docx_path.relative_to(ROOT)),
        "report_sha256": sha256(docx_path),
        "visualization_data": str((VISUALS / "visualization_data.json").relative_to(ROOT)),
        "visualization_files": sorted(p.name for p in VISUALS.glob("*.png")),
        "docx_validation": {
            "python_docx_reopen": "PASS",
            "required_sections": "PASS",
            "required_run_ids": "PASS",
            "tables": len(verified.tables),
            "embedded_figures": len(verified.inline_shapes),
            "libreoffice_layout_render": "NOT AVAILABLE (soffice not installed)",
        },
    }
    generation_path = REPORTS / "report_generation" / "generation_metadata.json"
    generation_path.parent.mkdir(parents=True, exist_ok=True)
    generation_path.write_text(json.dumps(generation_metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    checksum_path = checksums_dir / "sha256_manifest.txt"
    with checksum_path.open("a", encoding="utf-8") as stream:
        stream.write(f"{sha256(generation_path)}  {generation_path.relative_to(ROOT)}\n")
    print(json.dumps({
        "report": str(docx_path),
        "markdown": str(markdown_report),
        "visualizations": [str(p) for p in sorted(VISUALS.glob("*.png"))],
        "manifest": str(manifest_path),
        "checksums": str(checksums_dir / "sha256_manifest.txt"),
        "historical_record_count": len(hist),
        "runs": [
            {"id": RUN_1_ID, "passed": run1["summary"]["passed"], "failed": run1["summary"]["failed"]},
            {"id": RUN_2_ID, "passed": run2["summary"]["passed"], "failed": run2["summary"]["failed"]},
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
