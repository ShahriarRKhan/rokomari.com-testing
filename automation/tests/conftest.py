import os
import time
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from config.production_safety import ProductionSafetyPolicy
from utilities.evidence_manager import EvidenceManager
from utilities.reporting import build_summary, write_human_summary, write_machine_summary

pytest_plugins = (
    "step_definitions.search_steps",
    "step_definitions.filter_steps",
    "step_definitions.account_safety_steps",
)

_SESSION_START = time.perf_counter()
_AUTOMATION_ROOT = Path(__file__).resolve().parents[1]


def pytest_configure(config):
    manager = EvidenceManager(_AUTOMATION_ROOT / "evidence")
    manager.save_environment(
        {
            "headless": os.getenv("HEADLESS", "true").lower() != "false",
            "base_url": os.getenv(
                "ROKOMARI_BASE_URL",
                "https://www.rokomari.com",
            ),
        }
    )
    config._evidence_manager = manager
    config._session_start = _SESSION_START


def pytest_sessionfinish(session, exitstatus):
    manager = getattr(session.config, "_evidence_manager", None)
    if manager is None:
        return

    terminal = session.config.pluginmanager.get_plugin("terminalreporter")
    stats = terminal.stats if terminal else {}
    summary = build_summary(
        stats,
        manager.run_id,
        {
            "headless": os.getenv("HEADLESS", "true").lower() != "false",
            "base_url": os.getenv(
                "ROKOMARI_BASE_URL",
                "https://www.rokomari.com",
            ),
        },
        time.perf_counter() - getattr(
            session.config,
            "_session_start",
            _SESSION_START,
        ),
    )
    write_machine_summary(manager, summary)
    write_human_summary(manager, summary)


@pytest.fixture(scope="session")
def safety_policy():
    policy = ProductionSafetyPolicy.from_environment()
    policy.validate()
    return policy


@pytest.fixture(scope="session")
def browser():
    headless = os.getenv("HEADLESS", "true").lower() != "false"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture(scope="session")
def run_directory(pytestconfig):
    return pytestconfig._evidence_manager


@pytest.fixture
def page(request, browser, safety_policy, run_directory):
    context = browser.new_context(
        viewport={"width": 1280, "height": 900},
        locale="en-US",
    )
    context.set_default_timeout(30_000)
    context.set_default_navigation_timeout(60_000)

    def enforce_request_safety(route, request):
        if request.method not in ("GET", "HEAD", "OPTIONS"):
            route.abort("blockedbyclient")
            return
        if request.is_navigation_request() and safety_policy.is_blocked_navigation(
            request.url
        ):
            route.abort("blockedbyclient")
            return
        route.continue_()

    context.route("**/*", enforce_request_safety)
    page = context.new_page()
    page.set_default_timeout(30_000)
    console_errors = []
    failed_responses = []

    page.on(
        "console",
        lambda message: console_errors.append(message.text)
        if message.type == "error"
        else None,
    )
    page.on(
        "response",
        lambda response: failed_responses.append(
            {
                "url": response.url,
                "status": response.status,
            }
        )
        if response.status >= 400
        else None,
    )
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield page
    outcome = getattr(request.node, "rep_call", None)
    scenario_name = run_directory.safe_name(request.node.nodeid)
    run_directory.screenshot(page, f"{scenario_name}_final")
    trace_path = run_directory.traces / f"{scenario_name}.zip"
    context.tracing.stop(path=str(trace_path))
    run_directory.save_metadata(
        f"{scenario_name}_execution",
        {
            "test": request.node.nodeid,
            "url": page.url,
            "title": page.title(),
            "outcome": outcome.outcome if outcome else "unknown",
            "console_errors": console_errors[-20:],
            "failed_responses": failed_responses[-20:],
        },
    )
    log_path = run_directory.logs / f"{scenario_name}.log"
    log_lines = [
        f"test={request.node.nodeid}",
        f"url={page.url}",
        f"title={page.title()}",
        f"outcome={outcome.outcome if outcome else 'unknown'}",
    ]
    log_lines.extend(
        f"console_error={message}" for message in console_errors[-20:]
    )
    log_lines.extend(
        f"failed_response={item['status']} {item['url']}"
        for item in failed_responses[-20:]
    )
    log_path.write_text("\n".join(log_lines), encoding="utf-8")
    context.close()


@pytest.fixture
def evidence_dir(run_directory):
    return run_directory.run_directory


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
