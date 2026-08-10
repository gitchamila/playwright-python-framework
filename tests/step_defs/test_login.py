"""
Step definitions and scenario bindings for login.feature.
"""

from pytest_bdd import scenarios, when, then, parsers

from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage

scenarios("../features/login.feature")


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------

@when(parsers.parse('I enter username "{username}"'))
def enter_username(login_page: LoginPage, username: str):
    login_page.enter_username(username)


@when(parsers.parse('I enter password "{password}"'))
def enter_password(login_page: LoginPage, password: str):
    login_page.enter_password(password)


@when("I leave the username field empty")
def leave_username_empty(login_page: LoginPage):
    login_page.enter_username("")


@when("I leave the password field empty")
def leave_password_empty(login_page: LoginPage):
    login_page.enter_password("")


@when("I click the login button")
def click_login(login_page: LoginPage):
    login_page.click_login()


@when("I open the side menu")
def open_side_menu(login_page: LoginPage):
    login_page.open_menu()


@when("I click the logout link")
def click_logout(login_page: LoginPage):
    login_page.wait_for_selector(LoginPage.LOGOUT_LINK)
    login_page.click(LoginPage.LOGOUT_LINK)


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------

@then("I should be redirected to the inventory page")
def verify_inventory_page(inventory_page: InventoryPage):
    assert inventory_page.is_displayed(), "Inventory page is not displayed"


@then("I should be on the login page")
def verify_login_page(login_page: LoginPage):
    assert login_page.is_displayed(), "Login page is not displayed"


@then(parsers.parse('I should see login error message containing "{error_text}"'))
def verify_login_error(login_page: LoginPage, error_text: str):
    actual_error = login_page.get_error_message()
    assert error_text in actual_error, (
        f"Expected error containing '{error_text}', got '{actual_error}'"
    )
