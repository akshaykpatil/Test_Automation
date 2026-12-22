from playwright.sync_api import Locator, Page

from framework.pages.base_page import BasePage


class CheckboxesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.checkbox1: Locator = page.locator("#checkbox1")
        self.checkbox2: Locator = page.locator("#checkbox2")

    def toggle_checkboxes(self) -> None:
        self.checkbox1.check()
        self.checkbox2.uncheck()
