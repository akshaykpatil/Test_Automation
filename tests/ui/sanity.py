import pytest
from playwright.sync_api import Page, expect

from framework.config import BASE_URL


@pytest.mark.ui
def test_home_page_loads(page: Page) -> None:
    response = page.goto(BASE_URL, wait_until="domcontentloaded")

    assert response is not None and response.ok
    expect(page).to_have_title(
        "Automation Testing Practice Website for QA and Developers | UI and API"
    )
    expect(page.get_by_role("link", name="Test Login Page")).to_be_visible()


@pytest.mark.ui
def test_login_with_valid_credentials(page: Page) -> None:
    response = page.goto(f"{BASE_URL}/login", wait_until="domcontentloaded")

    assert response is not None and response.ok
    page.get_by_label("Username").fill("practice")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}/secure")
    expect(page.get_by_text("Welcome to the Secure Area.")).to_be_visible()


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
    response = page.goto(f"{BASE_URL}/login", wait_until="domcontentloaded")

    assert response is not None and response.ok
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}/login")
    expect(page.locator("#flash")).to_be_visible()
    expect(page.locator("#flash")).to_contain_text(error_message)


@pytest.mark.ui
def test_checkbox_defaults_and_toggle(page: Page) -> None:
    response = page.goto(f"{BASE_URL}/checkboxes", wait_until="domcontentloaded")

    assert response is not None and response.ok
    checkbox1 = page.locator("#checkbox1")
    checkbox2 = page.locator("#checkbox2")

    expect(checkbox1).not_to_be_checked()
    expect(checkbox2).to_be_checked()

    checkbox1.check()
    checkbox2.uncheck()

    expect(checkbox1).to_be_checked()
    expect(checkbox2).not_to_be_checked()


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
