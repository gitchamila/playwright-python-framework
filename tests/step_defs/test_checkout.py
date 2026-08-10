"""
Step definitions and scenario bindings for checkout.feature.
"""

from pytest_bdd import scenarios, when, then, parsers

from src.pages.checkout_page import CheckoutPage

scenarios("../features/checkout.feature")


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------

@when(parsers.re(r'I fill in checkout information with "(?P<first>[^"]*)" "(?P<last>[^"]*)" "(?P<zip_code>[^"]*)"'))
def fill_checkout_info(checkout_page: CheckoutPage, first: str, last: str, zip_code: str):
    checkout_page.fill_checkout_info(first, last, zip_code)


@when("I continue to the summary page")
def continue_to_summary(checkout_page: CheckoutPage):
    checkout_page.click_continue()


@when("I click the finish button")
def click_finish(checkout_page: CheckoutPage):
    checkout_page.click_finish()


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------

@then(parsers.parse('I should see the order confirmation header "{header}"'))
def verify_confirmation_header(checkout_page: CheckoutPage, header: str):
    actual = checkout_page.get_confirmation_header()
    assert actual == header, (
        f"Expected confirmation header '{header}', got '{actual}'"
    )


@then(parsers.parse('I should see checkout error message containing "{error_text}"'))
def verify_checkout_error(checkout_page: CheckoutPage, error_text: str):
    actual_error = checkout_page.get_error_message()
    assert error_text in actual_error, (
        f"Expected error containing '{error_text}', got '{actual_error}'"
    )


@then(parsers.parse('the order summary should contain "{product_name}"'))
def verify_summary_contains(checkout_page: CheckoutPage, product_name: str):
    items = checkout_page.get_summary_items()
    assert product_name in items, (
        f"Expected '{product_name}' in summary, found: {items}"
    )
