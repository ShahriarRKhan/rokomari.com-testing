import json
from pathlib import Path

import pytest

from pages.search_page import SearchPage


@pytest.mark.smoke
def test_homepage_opens(page, evidence_dir):
    page.goto("https://www.rokomari.com", wait_until="domcontentloaded")
    page.locator("body").wait_for(state="visible", timeout=30_000)
    page.screenshot(
        path=str(evidence_dir / "screenshots" / "homepage_smoke.png"),
        full_page=True,
    )
    assert "Rokomari" in page.title()


@pytest.mark.search
@pytest.mark.parametrize(
    ("scenario_id", "query"),
    json.loads(
        (
            Path(__file__).resolve().parents[1]
            / "test_data"
            / "search_cases.json"
        ).read_text(encoding="utf-8")
    ),
)
def test_public_search_returns_or_handles_an_empty_state(
    page, evidence_dir, scenario_id, query
):
    search = SearchPage(page)
    search.open_search(query)

    page.locator("body").wait_for(state="visible", timeout=30_000)
    content = page.locator("body").inner_text()
    page.screenshot(
        path=str(evidence_dir / "screenshots" / f"{scenario_id}_{query[:12]}.png"),
        full_page=True,
    )

    assert "Internal Server Error" not in content
    assert "Application Error" not in content
    assert "term=" in page.url
    if scenario_id == "SRCH-10":
        assert search.result_card_count() == 0
    else:
        assert search.result_card_count() > 0


@pytest.mark.search
def test_api_bs_06_no_results_html_search_state(page, evidence_dir):
    search = SearchPage(page)
    query = "qzxvNoSuchRokomariBook_84721"

    with page.expect_navigation(timeout=60_000) as navigation:
        search.open_search(query)

    response = navigation.value
    status = response.status if response else None
    content_type = response.header_value("content-type") if response else None

    page.locator("body").wait_for(state="visible", timeout=30_000)
    card_count = search.result_card_count()
    body = page.locator("body").inner_text()

    page.screenshot(
        path=str(evidence_dir / "screenshots" / "API-BS-06_no_results.png"),
        full_page=True,
    )

    assert status == 200, f"Expected HTTP 200 for the no-results HTML search, got {status}"
    assert content_type and "text/html" in content_type.lower(), (
        f"Expected text/html response, got {content_type}"
    )
    assert "Internal Server Error" not in body
    assert "Application Error" not in body
    assert card_count == 0, (
        f"Expected 0 rendered book cards for {query}, got {card_count}"
    )


@pytest.mark.search
def test_api_bs_04_json_structure_and_api_bs_05_titles_from_browser(page, evidence_dir):
    query = "হিমু"
    json_responses = []

    def capture(response):
        if "/ecom/api/searchautocomplete/v2" not in response.url:
            return
        try:
            payload = response.json()
        except Exception:
            payload = None
        json_responses.append(
            {
                "status": response.status,
                "content_type": response.headers.get("content-type", ""),
                "payload": payload,
            }
        )

    page.on("response", capture)
    page.goto("https://www.rokomari.com", wait_until="domcontentloaded", timeout=60_000)
    search = page.locator("#desktop_search_field")
    search.wait_for(state="visible", timeout=30_000)
    search.fill(query)
    search.press("Enter")
    page.wait_for_timeout(10_000)

    matching = [
        response
        for response in json_responses
        if response["status"] == 200
        and "application/json" in response["content_type"].lower()
        and isinstance(response["payload"], dict)
    ]

    evidence_dir_results = evidence_dir / "results"
    evidence_dir_results.mkdir(parents=True, exist_ok=True)
    evidence_file = evidence_dir_results / "API-BS-04_05_browser_json.json"
    evidence_file.write_text(
        json.dumps(
            {"query": query, "responses": matching},
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    assert matching, "Expected the browser to observe an application/json autocomplete response"
    payload = matching[-1]["payload"]
    assert isinstance(payload, dict), (
        f"Expected JSON object, got {type(payload).__name__}"
    )

    model_searches = payload.get("modelSearches")
    assert isinstance(model_searches, list), (
        f"Expected modelSearches to be a list, got {type(model_searches).__name__}"
    )

    representative_titles = []
    for item in model_searches:
        assert isinstance(item, dict), f"Expected autocomplete item object, got {type(item).__name__}"
        label = item.get("label")
        assert isinstance(label, str) and label.strip(), (
            f"Expected non-empty string label, got {label!r}"
        )
        representative_titles.append(label)

    assert representative_titles, "Expected at least one non-empty autocomplete title"
