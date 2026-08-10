"""
Shared BDD step definitions used across multiple feature files.

Steps defined here (e.g. navigation, authentication) are automatically
available in every step_defs/test_*.py file because pytest-bdd discovers
steps from conftest fixtures.
"""

import pytest
from pytest_bdd import given, when, parsers

from src.config.settings import settings
from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage


# ---------------------------------------------------------------------------
# Shared Given steps
# ---------------------------------------------------------------------------

@given("I am on the login page")
def navigate_to_login(login_page: LoginPage):
    login_page.navigate()


@given("I am logged in as a standard user")
def logged_in_standard_user(login_page: LoginPage):
    login_page.login(settings.STANDARD_USER, settings.STANDARD_PASSWORD)
    login_page.wait_for_url_contains("inventory")


@given(parsers.parse('I have added "{product_slug}" to the cart'))
def add_product_to_cart(inventory_page: InventoryPage, product_slug: str):
    inventory_page.add_to_cart_by_product(product_slug)


@given("I go to the cart page")
def navigate_to_cart(inventory_page: InventoryPage):
    inventory_page.go_to_cart()


@given("I proceed to checkout")
def proceed_to_checkout(cart_page):
    cart_page.click_checkout()


# ---------------------------------------------------------------------------
# Shared When steps
# ---------------------------------------------------------------------------

@when("I go to the cart page")
def when_go_to_cart(inventory_page: InventoryPage):
    inventory_page.go_to_cart()
