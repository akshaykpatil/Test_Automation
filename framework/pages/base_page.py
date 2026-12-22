from playwright.sync_api import Page

from framework.config import BASE_URL


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, path: str = "/") -> None:
        url = f"{BASE_URL}{path}"
        response = self.page.goto(url, wait_until="domcontentloaded")

        assert response is not None, f"No response received when navigating to {url}"
        assert response.ok, f"Navigation to {url} failed with status {response.status}"
