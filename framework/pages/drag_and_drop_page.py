from playwright.sync_api import Locator, Page

from framework.pages.base_page import BasePage


class DragAndDropPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.column_a: Locator = page.locator("#column-a")
        self.column_b: Locator = page.locator("#column-b")

    def drag_a_to_b(self) -> None:
        self.column_a.drag_to(self.column_b)
