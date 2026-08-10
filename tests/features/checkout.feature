Feature: Checkout Flow
  As a logged-in customer with items in my cart
  I want to complete the checkout process
  So that I can purchase my selected products

  Background:
    Given I am on the login page
    And I am logged in as a standard user
    And I have added "backpack" to the cart
    And I go to the cart page
    And I proceed to checkout

  @smoke
  Scenario: Complete checkout successfully
    When I fill in checkout information with "John" "Doe" "12345"
    And I continue to the summary page
    And I click the finish button
    Then I should see the order confirmation header "Thank you for your order!"

  @regression
  Scenario Outline: Checkout fails with missing information
    When I fill in checkout information with "<first_name>" "<last_name>" "<postal_code>"
    And I continue to the summary page
    Then I should see checkout error message containing "<error_text>"

    Examples:
      | first_name | last_name | postal_code | error_text                      |
      |            | Doe       | 12345       | Error: First Name is required   |
      | John       |           | 12345       | Error: Last Name is required    |
      | John       | Doe       |             | Error: Postal Code is required  |

  @regression
  Scenario: Order summary shows correct items
    When I fill in checkout information with "John" "Doe" "12345"
    And I continue to the summary page
    Then the order summary should contain "Sauce Labs Backpack"
