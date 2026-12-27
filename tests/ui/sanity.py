import pytest
from playwright.sync_api import Page, expect

from framework.config import BASE_URL
from framework.pages import (
    CheckboxesPage,
    DragAndDropPage,
    HomePage,
    LoginPage,
)


@pytest.mark.ui
def test_home_page_loads(page: Page) -> None:
    home_page = HomePage(page)
    home_page.open()

    expect(home_page.page).to_have_title(
        "Automation Testing Practice Website for QA and Developers | UI and API"
    )
    expect(home_page.login_link).to_be_visible()


@pytest.mark.ui
def test_login_with_valid_credentials(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.open("/login")

    login_page.login("practice", "SuperSecretPassword!")

    expect(login_page.page).to_have_url(f"{BASE_URL}/secure")
    expect(login_page.welcome_message).to_be_visible()


@pytest.mark.ui
@pytest.mark.parametrize(
    ("username", "password", "error_message"),
    [
        ("wrongUser", "SuperSecretPassword!", "invalid!"),
        ("practice", "wrongPassword", "Your password is invalid!"),
    ],
    ids=["invalid-username", "invalid-password"],
)
def test_login_rejects_invalid_credentials(
    page: Page, username: str, password: str, error_message: str
) -> None:
    login_page = LoginPage(page)
    login_page.open("/login")

    login_page.login(username, password)

    expect(login_page.page).to_have_url(f"{BASE_URL}/login")
    expect(login_page.flash_message).to_be_visible()
    expect(login_page.flash_message).to_contain_text(error_message)


@pytest.mark.ui
def test_checkbox_defaults_and_toggle(page: Page) -> None:
    checkboxes_page = CheckboxesPage(page)
    checkboxes_page.open("/checkboxes")

    expect(checkboxes_page.checkbox1).not_to_be_checked()
    expect(checkboxes_page.checkbox2).to_be_checked()

    checkboxes_page.toggle_checkboxes()

    expect(checkboxes_page.checkbox1).to_be_checked()
    expect(checkboxes_page.checkbox2).not_to_be_checked()


@pytest.mark.ui
def test_drag_and_drop_swaps_columns(page: Page) -> None:
    drag_and_drop_page = DragAndDropPage(page)
    drag_and_drop_page.open("/drag-and-drop")

    expect(drag_and_drop_page.column_a).to_contain_text("A")
    expect(drag_and_drop_page.column_b).to_contain_text("B")

    drag_and_drop_page.drag_and_drop(
        drag_and_drop_page.column_a,
        drag_and_drop_page.column_b,
    )

    expect(drag_and_drop_page.column_a).to_contain_text("B")
    expect(drag_and_drop_page.column_b).to_contain_text("A")

@pytest.mark.ui
def test_drag_drop_circles(page: Page) -> None:
    drag_and_drop_page = DragAndDropPage(page)
    drag_and_drop_page.open("/drag-and-drop-circles")

    expect(drag_and_drop_page.red_circle).to_be_visible()
    expect(drag_and_drop_page.blue_circle).to_be_visible()
    expect(drag_and_drop_page.green_circle).to_be_visible()

    drag_and_drop_page.drag_and_drop(
        drag_and_drop_page.red_circle,
        drag_and_drop_page.drop_box
    )
    drag_and_drop_page.drag_and_drop(
        drag_and_drop_page.blue_circle,
        drag_and_drop_page.drop_box
    )
    drag_and_drop_page.drag_and_drop(
        drag_and_drop_page.green_circle,
        drag_and_drop_page.drop_box
    )

    expect(drag_and_drop_page.drop_red_circle).to_be_visible()
    expect(drag_and_drop_page.drop_blue_circle).to_be_visible()
    expect(drag_and_drop_page.drop_green_circle).to_be_visible()
