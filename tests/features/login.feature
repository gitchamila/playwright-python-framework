Feature: User Login
  As a customer of SauceDemo
  I want to log into the store
  So that I can browse and purchase products

  Background:
    Given I am on the login page

  @smoke
  Scenario: Successful login with valid credentials
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should be redirected to the inventory page

  @regression
  Scenario: Logout from the application
    Given I am logged in as a standard user
    When I open the side menu
    And I click the logout link
    Then I should be on the login page

  @regression
  Scenario Outline: Failed login with invalid credentials
    When I enter username "<username>"
    And I enter password "<password>"
    And I click the login button
    Then I should see login error message containing "<error_text>"

    Examples:
      | username        | password     | error_text                                                    |
      | locked_out_user | secret_sauce | Epic sadface: Sorry, this user has been locked out            |
      | invalid_user    | wrong_pass   | Username and password do not match any user in this service   |

  @regression
  Scenario: Login with empty username
    When I leave the username field empty
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see login error message containing "Username is required"

  @regression
  Scenario: Login with empty password
    When I enter username "standard_user"
    And I leave the password field empty
    And I click the login button
    Then I should see login error message containing "Password is required"
