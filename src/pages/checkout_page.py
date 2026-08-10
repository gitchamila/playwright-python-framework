"""Page Object for the SauceDemo checkout pages (step one, step two, complete)."""

from __future__ import annotations

from playwright.sync_api import Page

from src.pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Encapsulates interactions with the checkout flow pages."""

    # Step One selectors
    FIRST_NAME_INPUT = "[data-test='firstName']"
    LAST_NAME_INPUT = "[data-test='lastName']"
    POSTAL_CODE_INPUT = "[data-test='postalCode']"
    CONTINUE_BUTTON = "[data-test='continue']"
    CANCEL_BUTTON = "[data-test='cancel']"
    ERROR_MESSAGE = "[data-test='error']"

    # Step Two selectors
    FINISH_BUTTON = "[data-test='finish']"
    SUMMARY_TOTAL = "[data-test='total-label']"
    ITEM_NAME = "[data-test='inventory-item-name']"

    # Complete selectors
    COMPLETE_HEADER = "[data-test='complete-header']"
    COMPLETE_TEXT = "[data-test='complete-text']"
    BACK_HOME_BUTTON = "[data-test='back-to-products']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ---- Step One ----------------------------------------------------------

    def fill_checkout_info(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        """Fill in the checkout information form."""
        self.fill_input(self.FIRST_NAME_INPUT, first_name)
        self.fill_input(self.LAST_NAME_INPUT, last_name)
        self.fill_input(self.POSTAL_CODE_INPUT, postal_code)

    def click_continue(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    def click_cancel(self) -> None:
        self.click(self.CANCEL_BUTTON)

    def get_error_message(self) -> str:
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)

    # ---- Step Two ----------------------------------------------------------

    def get_summary_items(self) -> list[str]:
        elements = self._page.locator(self.ITEM_NAME).all()
        return [el.inner_text() for el in elements]

    def get_total_price(self) -> str:
        return self.get_text(self.SUMMARY_TOTAL)

    def click_finish(self) -> None:
        self.click(self.FINISH_BUTTON)

    # ---- Complete ----------------------------------------------------------

    def get_confirmation_header(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    def get_confirmation_text(self) -> str:
        return self.get_text(self.COMPLETE_TEXT)

    def click_back_home(self) -> None:
        self.click(self.BACK_HOME_BUTTON)
