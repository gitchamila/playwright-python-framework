Feature: Shopping Cart
  As a logged-in customer
  I want to manage items in my cart
  So that I can prepare for checkout

  Background:
    Given I am on the login page
    And I am logged in as a standard user

  @smoke
  Scenario: Add a single item to the cart
    When I add "backpack" to the cart
    And I go to the cart page
    Then I should see 1 item in the cart
    And the cart should contain "Sauce Labs Backpack"

  @regression
  Scenario: Add multiple items to the cart
    When I add "backpack" to the cart
    And I add "bike-light" to the cart
    And I go to the cart page
    Then I should see 2 items in the cart

  @regression
  Scenario: Remove an item from the cart
    When I add "backpack" to the cart
    And I go to the cart page
    And I remove "sauce-labs-backpack" from the cart
    Then I should see 0 items in the cart

  @regression
  Scenario: Continue shopping from the cart page
    When I add "backpack" to the cart
    And I go to the cart page
    And I click the continue shopping button
    Then I should be redirected to the inventory page
