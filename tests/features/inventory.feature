Feature: Product Inventory
  As a logged-in customer
  I want to view and sort products
  So that I can find items I want to purchase

  Background:
    Given I am on the login page
    And I am logged in as a standard user

  @smoke
  Scenario: Products are displayed on the inventory page
    Then I should see the inventory page title "Products"
    And I should see at least 1 product listed

  @regression
  Scenario: Sort products by name A to Z
    When I sort products by "az"
    Then the first product name should be "Sauce Labs Backpack"

  @regression
  Scenario: Sort products by name Z to A
    When I sort products by "za"
    Then the first product name should be "Test.allTheThings() T-Shirt (Red)"

  @regression
  Scenario: Sort products by price low to high
    When I sort products by "lohi"
    Then the first product price should be "$7.99"

  @regression
  Scenario: Add product to cart updates the badge count
    When I add "backpack" to the cart
    Then the cart badge should show 1
    When I add "bike-light" to the cart
    Then the cart badge should show 2
