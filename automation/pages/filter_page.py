from pages.base_page import BasePage


class FilterPage(BasePage):
    def open_catalogue(self):
        self.open("/book")
        self.page.wait_for_load_state("domcontentloaded")
        self.page.locator("body").wait_for(state="visible", timeout=30_000)

    def author_filter_count(self):
        return self.page.locator("label[for^='authorIds']").count()

    def publisher_filter_count(self):
        return self.page.locator("label[for^='publisherIds']").count()

    def author_filter_label(self, author_id):
        return self.page.locator(f"label[for='authorIds{author_id}']")

    def publisher_filter_label(self, publisher_id):
        return self.page.locator(f"label[for='publisherIds{publisher_id}']")

    def apply_author(self, author_name):
        routes = {
            "আগাথা ক্রিস্টি": "/book/author/14131/agatha-christie",
            "হুমায়ূন আহমেদ": "/book/author/1/humayun-ahmed",
        }
        route = routes.get(author_name)
        if route is None:
            raise RuntimeError(f"No verified author route for {author_name}")
        self.page.goto(
            f"{self.base_url}{route}",
            wait_until="domcontentloaded",
            timeout=60_000,
        )
        self.page.locator("#js--desktop-header-container").wait_for(
            state="attached",
            timeout=30_000,
        )

    def selected_author_ids(self):
        if "/book/author/" in self.page.url:
            return [self.page.url]
        return self.page.locator(
            "input[type=checkbox][id^='authorIds']:checked"
        ).evaluate_all("els => els.map(e => e.id)")

    def result_card_count(self):
        return self.page.locator("a[href^='/book/']").count()

    def next_page(self):
        separator = "&" if "?" in self.page.url else "?"
        next_url = f"{self.page.url}{separator}page=2"
        self.page.goto(next_url, wait_until="domcontentloaded", timeout=60_000)
