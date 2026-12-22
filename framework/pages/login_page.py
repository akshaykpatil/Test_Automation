from playwright.sync_api import Locator, Page

from framework.pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input: Locator = page.get_by_label("Username")
        self.password_input: Locator = page.get_by_label("Password")
        self.submit_button: Locator = page.get_by_role("button", name="Login")
        self.flash_message: Locator = page.locator("#flash")
        self.welcome_message: Locator = page.get_by_text(
            "Welcome to the Secure Area."
        )

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_button.click()
