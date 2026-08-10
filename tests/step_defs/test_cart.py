"""
Step definitions and scenario bindings for cart.feature.
"""

from pytest_bdd import scenarios, when, then, parsers

from src.pages.inventory_page import InventoryPage
from src.pages.cart_page import CartPage

scenarios("../features/cart.feature")


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------

@when(parsers.parse('I add "{product_slug}" to the cart'))
def add_product(inventory_page: InventoryPage, product_slug: str):
    inventory_page.add_to_cart_by_product(product_slug)


@when(parsers.parse('I remove "{product_slug}" from the cart'))
def remove_product(cart_page: CartPage, product_slug: str):
    cart_page.remove_item_by_name(product_slug)


@when("I click the continue shopping button")
def click_continue_shopping(cart_page: CartPage):
    cart_page.click_continue_shopping()


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------

@then(parsers.parse("I should see {count:d} item in the cart"))
@then(parsers.parse("I should see {count:d} items in the cart"))
def verify_cart_item_count(cart_page: CartPage, count: int):
    actual_count = cart_page.get_cart_item_count()
    assert actual_count == count, (
        f"Expected {count} items in cart, got {actual_count}"
    )


@then(parsers.parse('the cart should contain "{product_name}"'))
def verify_cart_contains(cart_page: CartPage, product_name: str):
    items = cart_page.get_cart_item_names()
    assert product_name in items, (
        f"Expected '{product_name}' in cart, found: {items}"
    )


@then("I should be redirected to the inventory page")
def verify_inventory_redirect(inventory_page: InventoryPage):
    assert inventory_page.is_displayed(), "Inventory page is not displayed"
