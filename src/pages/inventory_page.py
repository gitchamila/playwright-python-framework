"""Page Object for the SauceDemo inventory (products) page."""

from __future__ import annotations

from playwright.sync_api import Page

from src.pages.base_page import BasePage


class InventoryPage(BasePage):
    """Encapsulates interactions with the product inventory page."""

    # Selectors
    TITLE = "[data-test='title']"
    INVENTORY_LIST = "[data-test='inventory-list']"
    INVENTORY_ITEM = "[data-test='inventory-item']"
    ITEM_NAME = "[data-test='inventory-item-name']"
    ITEM_PRICE = "[data-test='inventory-item-price']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    CART_LINK = "[data-test='shopping-cart-link']"
    ADD_TO_CART_PREFIX = "[data-test='add-to-cart-sauce-labs-"
    REMOVE_PREFIX = "[data-test='remove-sauce-labs-"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def is_displayed(self) -> bool:
        return self.is_element_visible(self.INVENTORY_LIST)

    def get_page_title(self) -> str:
        return self.get_text(self.TITLE)

    def get_product_names(self) -> list[str]:
        """Return a list of all visible product names."""
        elements = self._page.locator(self.ITEM_NAME).all()
        return [el.inner_text() for el in elements]

    def get_product_prices(self) -> list[str]:
        """Return a list of all visible product prices."""
        elements = self._page.locator(self.ITEM_PRICE).all()
        return [el.inner_text() for el in elements]

    def get_product_count(self) -> int:
        return self.get_element_count(self.INVENTORY_ITEM)

    def sort_by(self, option_value: str) -> None:
        """Sort products using the dropdown.

        Values: 'az', 'za', 'lohi', 'hilo'
        """
        self._page.locator(self.SORT_DROPDOWN).select_option(option_value)

    def add_to_cart_by_product(self, product_slug: str) -> None:
        """Add a product to the cart by its slug (e.g. 'backpack')."""
        selector = f"{self.ADD_TO_CART_PREFIX}{product_slug}']"
        self.click(selector)

    def remove_product(self, product_slug: str) -> None:
        selector = f"{self.REMOVE_PREFIX}{product_slug}']"
        self.click(selector)

    def get_cart_badge_count(self) -> int:
        if not self.is_element_visible(self.CART_BADGE):
            return 0
        text = self.get_text(self.CART_BADGE)
        return int(text)

    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)
