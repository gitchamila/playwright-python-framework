"""
Step definitions and scenario bindings for inventory.feature.
"""

from pytest_bdd import scenarios, when, then, parsers

from src.pages.inventory_page import InventoryPage

scenarios("../features/inventory.feature")


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------

@when(parsers.parse('I sort products by "{sort_option}"'))
def sort_products(inventory_page: InventoryPage, sort_option: str):
    inventory_page.sort_by(sort_option)


@when(parsers.parse('I add "{product_slug}" to the cart'))
def add_product(inventory_page: InventoryPage, product_slug: str):
    inventory_page.add_to_cart_by_product(product_slug)


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------

@then(parsers.parse('I should see the inventory page title "{title}"'))
def verify_page_title(inventory_page: InventoryPage, title: str):
    actual_title = inventory_page.get_page_title()
    assert actual_title == title, (
        f"Expected title '{title}', got '{actual_title}'"
    )


@then(parsers.parse("I should see at least {count:d} product listed"))
def verify_product_count(inventory_page: InventoryPage, count: int):
    actual_count = inventory_page.get_product_count()
    assert actual_count >= count, (
        f"Expected at least {count} products, got {actual_count}"
    )


@then(parsers.parse('the first product name should be "{expected_name}"'))
def verify_first_product_name(inventory_page: InventoryPage, expected_name: str):
    names = inventory_page.get_product_names()
    assert len(names) > 0, "No products found"
    assert names[0] == expected_name, (
        f"Expected first product '{expected_name}', got '{names[0]}'"
    )


@then(parsers.parse('the first product price should be "{expected_price}"'))
def verify_first_product_price(inventory_page: InventoryPage, expected_price: str):
    prices = inventory_page.get_product_prices()
    assert len(prices) > 0, "No product prices found"
    assert prices[0] == expected_price, (
        f"Expected first price '{expected_price}', got '{prices[0]}'"
    )


@then(parsers.parse("the cart badge should show {count:d}"))
def verify_cart_badge(inventory_page: InventoryPage, count: int):
    actual_count = inventory_page.get_cart_badge_count()
    assert actual_count == count, (
        f"Expected cart badge {count}, got {actual_count}"
    )
