"""Page Object for the SauceDemo shopping cart page."""

from __future__ import annotations

from playwright.sync_api import Page

from src.pages.base_page import BasePage


class CartPage(BasePage):
    """Encapsulates interactions with the shopping cart page."""

    # Selectors
    TITLE = "[data-test='title']"
    CART_ITEM = "[data-test='inventory-item']"
    ITEM_NAME = "[data-test='inventory-item-name']"
    ITEM_PRICE = "[data-test='inventory-item-price']"
    REMOVE_BUTTON = "button[data-test^='remove-']"
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_SHOPPING_BUTTON = "[data-test='continue-shopping']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def is_displayed(self) -> bool:
        return self.is_element_visible(self.CHECKOUT_BUTTON)

    def get_page_title(self) -> str:
        return self.get_text(self.TITLE)

    def get_cart_item_names(self) -> list[str]:
        elements = self._page.locator(self.ITEM_NAME).all()
        return [el.inner_text() for el in elements]

    def get_cart_item_count(self) -> int:
        return self.get_element_count(self.CART_ITEM)

    def remove_item_by_name(self, product_slug: str) -> None:
        """Remove an item by its slug (e.g. 'sauce-labs-backpack')."""
        selector = f"[data-test='remove-{product_slug}']"
        self.click(selector)

    def click_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

    def click_continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING_BUTTON)
