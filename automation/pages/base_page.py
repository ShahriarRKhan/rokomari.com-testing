import os


class BasePage:
    def __init__(
        self,
        page,
        base_url=None,
    ):
        self.page = page
        self.base_url = (
            base_url
            or os.getenv("ROKOMARI_BASE_URL", "https://www.rokomari.com")
        ).rstrip("/")

    def open(self, path="/"):
        response = self.page.goto(
            f"{self.base_url}{path}",
            wait_until="domcontentloaded",
            timeout=60_000,
        )
        self.page.locator("body").wait_for(state="visible", timeout=30_000)
        return response

