from urllib.parse import quote

from pages.base_page import BasePage


class SearchPage(BasePage):
    def open_search(self, query):
        self.open(f"/search?term={quote(query)}")
        self.page.wait_for_load_state("domcontentloaded")
        self.page.locator("body").wait_for(state="visible", timeout=30_000)

    def result_cards(self):
        return self.page.locator("a[href^='/book/']").filter(
            has=self.page.locator("img")
        )

    def search_summary(self):
        return self.page.get_by_text("Showing").first

    def result_card_count(self):
        return self.result_cards().count()
