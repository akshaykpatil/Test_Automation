from playwright.sync_api import Locator, Page

from framework.pages.base_page import BasePage


class DragAndDropPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.column_a: Locator = page.locator("#column-a")
        self.column_b: Locator = page.locator("#column-b")
        self.red_circle: Locator = page.locator('//div[@class="red"]')
        self.blue_circle: Locator = page.locator('//div[@class="blue"]')
        self.green_circle: Locator = page.locator('//div[@class="green"]')
        self.drop_box: Locator = page.locator('//div[@class="span-6 dragTarg"]')
        self.drop_blue_circle: Locator = page.locator('//div[@draggable="true" and @class= "red"]')
        self.drop_green_circle: Locator = page.locator('//div[@draggable="true" and @class= "blue"]')
        self.drop_red_circle: Locator = page.locator('//div[@draggable="true" and @class= "green"]')
    def drag_and_drop(self, draggable_element: Locator, drop_target: Locator) -> None:
        draggable_element.drag_to(drop_target)
