"""
Base Page Object providing reusable Playwright interaction methods.

Every page object in the framework inherits from BasePage so that
common actions (navigation, waiting, input, assertions) are defined
once and reused everywhere.
"""

from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from src.config.settings import settings


class BasePage:
    """Abstract base for all Page Objects."""

    def __init__(self, page: Page) -> None:
        self._page = page

    @property
    def page(self) -> Page:
        return self._page

    # ---- Navigation --------------------------------------------------------

    def navigate_to(self, path: str = "") -> None:
        """Navigate to *path* relative to the configured BASE_URL."""
        url = f"{settings.BASE_URL}/{path}".rstrip("/")
        self._page.goto(url, wait_until="domcontentloaded")

    def get_current_url(self) -> str:
        return self._page.url

    # ---- Element interactions ----------------------------------------------

    def click(self, selector: str) -> None:
        self._page.locator(selector).click()

    def fill_input(self, selector: str, value: str) -> None:
        field = self._page.locator(selector)
        field.clear()
        field.fill(value)

    def get_text(self, selector: str) -> str:
        return self._page.locator(selector).inner_text()

    def get_element_count(self, selector: str) -> int:
        return self._page.locator(selector).count()

    def is_element_visible(self, selector: str) -> bool:
        return self._page.locator(selector).is_visible()

    # ---- Waiting -----------------------------------------------------------

    def wait_for_selector(self, selector: str, timeout: int | None = None) -> None:
        self._page.locator(selector).wait_for(
            state="visible",
            timeout=timeout or settings.TIMEOUT,
        )

    def wait_for_url_contains(self, fragment: str) -> None:
        expect(self._page).to_have_url(re.compile(fragment))

    # ---- Screenshots -------------------------------------------------------

    def take_screenshot(self, path: str) -> bytes:
        """Capture a full-page screenshot and return the bytes."""
        return self._page.screenshot(path=path, full_page=True)
