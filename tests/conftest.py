"""
PyTest fixtures for Playwright browser lifecycle and Page Object injection.

Fixture scopes:
- browser:        session  – one browser instance for the entire run
- browser_context: function – fresh context per test for isolation
- page:           function – new page per test
- POM fixtures:   function – page object instances tied to each page
"""

import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from src.config.settings import settings
from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage


# ---------------------------------------------------------------------------
# Browser lifecycle
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def browser():
    """Launch a single browser instance for the session."""
    pw = sync_playwright().start()

    launcher = getattr(pw, settings.BROWSER)
    browser: Browser = launcher.launch(
        headless=settings.HEADLESS,
        args=["--start-maximized"],
    )

    yield browser

    browser.close()
    pw.stop()


@pytest.fixture()
def browser_context(browser: Browser):
    """Create a fresh browser context for each test."""
    context: BrowserContext = browser.new_context(
        no_viewport=True,
    )
    context.set_default_timeout(settings.TIMEOUT)

    yield context

    context.close()


@pytest.fixture()
def page(browser_context: BrowserContext):
    """Create a new page for each test."""
    new_page: Page = browser_context.new_page()

    yield new_page

    new_page.close()


# ---------------------------------------------------------------------------
# Page Object fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture()
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture()
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture()
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


# ---------------------------------------------------------------------------
# Convenience fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def authenticated_page(login_page: LoginPage) -> Page:
    """Return a page that is already logged in as the standard user."""
    login_page.navigate()
    login_page.login(settings.STANDARD_USER, settings.STANDARD_PASSWORD)
    login_page.wait_for_url_contains("inventory")
    return login_page.page
