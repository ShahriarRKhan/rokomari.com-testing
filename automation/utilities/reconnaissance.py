import json
from pathlib import Path

from playwright.sync_api import sync_playwright


BASE_URL = "https://www.rokomari.com"
EVIDENCE_DIR = Path(__file__).resolve().parents[1] / "evidence" / "run_01"


def inspect_public_pages():
    urls = [
        ("home", f"{BASE_URL}/"),
        ("login", f"{BASE_URL}/login"),
        ("book_catalogue", f"{BASE_URL}/book"),
        ("himu_search", f"{BASE_URL}/search?term=%E0%A6%B9%E0%A6%BF%E0%A6%AE%E0%A7%81"),
    ]

    metadata_dir = EVIDENCE_DIR / "run_metadata"
    screenshot_dir = EVIDENCE_DIR / "screenshots"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    output = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 900})

        for name, url in urls:
            response = page.goto(url, wait_until="domcontentloaded", timeout=60_000)
            page.locator("body").wait_for(state="visible", timeout=30_000)
            output.append(
                {
                    "name": name,
                    "url": page.url,
                    "status": response.status if response else None,
                    "title": page.title(),
                    "h1": page.locator("h1").all_inner_texts(),
                    "inputs": page.locator("input").evaluate_all(
                        "els => els.map(e => ({type:e.type,name:e.name,"
                        "placeholder:e.placeholder,aria:e.getAttribute('aria-label'),"
                        "id:e.id,visible:!!(e.offsetWidth||e.offsetHeight)}))"
                    ),
                    "buttons": page.locator("button").evaluate_all(
                        "els => els.slice(0,30).map(e => ({text:(e.innerText||'').trim(),"
                        "type:e.type,aria:e.getAttribute('aria-label'),"
                        "visible:!!(e.offsetWidth||e.offsetHeight)}))"
                    ),
                    "checkboxes": page.locator("input[type=checkbox]").count(),
                    "body_excerpt": page.locator("body").inner_text()[:2_500],
                }
            )
            page.screenshot(
                path=str(screenshot_dir / f"recon_{name}.png"),
                full_page=True,
            )

        browser.close()

    with (metadata_dir / "reconnaissance.json").open("w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    inspect_public_pages()
