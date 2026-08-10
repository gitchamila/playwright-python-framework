"""Page Object for the SauceDemo login page."""

from __future__ import annotations

from playwright.sync_api import Page

from src.pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates interactions with the login page."""

    # Selectors
    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ERROR_MESSAGE = "[data-test='error']"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"
    MENU_CLOSE_BUTTON = "#react-burger-cross-btn"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def navigate(self) -> None:
        """Open the login page."""
        self.navigate_to("")

    def enter_username(self, username: str) -> None:
        self.fill_input(self.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        self.fill_input(self.PASSWORD_INPUT, password)

    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        """Perform a complete login sequence."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)

    def is_displayed(self) -> bool:
        return self.is_element_visible(self.LOGIN_BUTTON)

    def open_menu(self) -> None:
        self.click(self.MENU_BUTTON)

    def logout(self) -> None:
        """Open side menu and click the logout link."""
        self.open_menu()
        self.wait_for_selector(self.LOGOUT_LINK)
        self.click(self.LOGOUT_LINK)
