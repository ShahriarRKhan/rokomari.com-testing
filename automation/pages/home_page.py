from pages.base_page import BasePage


class HomePage(BasePage):
    def open_home(self):
        self.open("/")

    @property
    def title(self):
        return self.page.title()

    def search_input(self):
        return self.page.locator("#desktop_search_field")
