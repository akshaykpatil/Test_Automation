import pytest
from playwright.sync_api import Page, expect

from framework.config import BASE_URL


@pytest.mark.ui
def test_drag_and_drop_swaps_columns(page: Page) -> None:
    response = page.goto(f"{BASE_URL}/drag-and-drop", wait_until="domcontentloaded")

    assert response is not None and response.ok
    column_a = page.locator("#column-a")
    column_b = page.locator("#column-b")

    expect(column_a).to_contain_text("A")
    expect(column_b).to_contain_text("B")

    column_a.drag_to(column_b)

    expect(column_a).to_contain_text("B")
    expect(column_b).to_contain_text("A")
