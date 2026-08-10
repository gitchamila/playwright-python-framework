# BDD Guide

## What is BDD?

Behaviour-Driven Development (BDD) bridges the gap between business stakeholders and technical teams by expressing requirements as executable scenarios in plain language.

This framework uses **pytest-bdd** which implements the Gherkin syntax popularised by Cucumber.

## Writing a Feature File

Feature files live in `tests/features/` and use the `.feature` extension.

### Basic Structure

```gherkin
Feature: Feature Name
  As a <role>
  I want to <goal>
  So that <benefit>

  Background:
    Given some precondition shared by all scenarios

  Scenario: Descriptive scenario name
    Given a starting state
    When an action is performed
    Then the expected outcome occurs
```

### Data-Driven Scenarios

Use `Scenario Outline` with an `Examples` table to run the same scenario with different data:

```gherkin
  Scenario Outline: Login fails with bad credentials
    When I enter username "<username>"
    And I enter password "<password>"
    And I click the login button
    Then I should see login error message containing "<error_text>"

    Examples:
      | username     | password  | error_text            |
      | bad_user     | bad_pass  | do not match          |
      | locked_user  | pass123   | has been locked out   |
```

### Tags

Use tags for selective execution:

```gherkin
  @smoke
  Scenario: Critical happy path
    ...

  @regression
  Scenario: Edge case
    ...
```

Run tagged tests: `pytest -m smoke`

## Writing Step Definitions

Step definitions live in `tests/step_defs/` and map Gherkin lines to Python code.

### Creating a New Step File

1. Create `tests/step_defs/test_<feature>.py`
2. Import and bind scenarios:

```python
from pytest_bdd import scenarios, given, when, then, parsers

scenarios("../features/<feature>.feature")
```

3. Define steps using decorators:

```python
@when(parsers.parse('I click the "{button_name}" button'))
def click_button(page_object, button_name):
    page_object.click_button(button_name)
```

### Shared Steps

Steps used across multiple features belong in `tests/step_defs/conftest.py`. For example, "Given I am logged in as a standard user" is shared because login is a precondition for inventory, cart, and checkout tests.

### Step Parameter Parsing

- **String parameters**: `parsers.parse('I enter "{value}"')` -- extracts quoted values
- **Integer parameters**: `parsers.parse('I should see {count:d} items')` -- extracts integers
- **No parameters**: `"I click the login button"` -- exact string match

## Adding a New Feature

1. Create `tests/features/new_feature.feature` with Gherkin scenarios
2. Create `tests/step_defs/test_new_feature.py` with `scenarios()` binding
3. If needed, create `src/pages/new_page.py` extending `BasePage`
4. Add a fixture for the new page object in `tests/conftest.py`
5. Implement step definitions using the page object fixture
6. Run: `pytest tests/step_defs/test_new_feature.py -v`

## Fixture Injection

Step definitions receive fixtures via function arguments (standard PyTest injection):

```python
@when("I add an item to the cart")
def add_item(inventory_page):  # <-- injected by PyTest
    inventory_page.add_to_cart_by_product("backpack")
```

Available fixtures: `login_page`, `inventory_page`, `cart_page`, `checkout_page`, `page`, `authenticated_page`.
