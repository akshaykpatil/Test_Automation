from playwright.sync_api import Locator, Page

from framework.pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.login_link: Locator = page.get_by_role("link", name="Test Login Page")
