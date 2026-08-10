# Architecture

## Overview

The framework follows a **3-layer BDD architecture** that cleanly separates test intent from implementation.

```
┌──────────────────────────────────────────────────┐
│  Layer 1: Feature Files (Gherkin)                │
│  tests/features/*.feature                        │
│  Business-readable scenarios in Given/When/Then   │
└──────────────────┬───────────────────────────────┘
                   │
┌──────────────────▼───────────────────────────────┐
│  Layer 2: Step Definitions (Glue Code)           │
│  tests/step_defs/test_*.py                       │
│  Maps Gherkin steps to Page Object method calls  │
└──────────────────┬───────────────────────────────┘
                   │
┌──────────────────▼───────────────────────────────┐
│  Layer 3: Page Object Model                      │
│  src/pages/*.py                                  │
│  Encapsulates locators and browser interactions  │
└──────────────────┬───────────────────────────────┘
                   │
┌──────────────────▼───────────────────────────────┐
│  Playwright Browser Engine                       │
│  Chromium / Firefox / WebKit                     │
└──────────────────────────────────────────────────┘
```

## Layer Details

### Layer 1 -- Feature Files

- Location: `tests/features/`
- Written in Gherkin syntax (Given / When / Then)
- Uses `Background` for shared preconditions
- Uses `Scenario Outline` + `Examples` for data-driven testing
- Tags (`@smoke`, `@regression`) for selective execution

### Layer 2 -- Step Definitions

- Location: `tests/step_defs/`
- Each `test_*.py` file binds scenarios from a feature file via `scenarios()`
- Shared steps (navigation, authentication) live in `tests/step_defs/conftest.py`
- Steps receive POM instances via PyTest fixture injection

### Layer 3 -- Page Object Model

- Location: `src/pages/`
- `BasePage` provides common Playwright interaction methods
- Each page class encapsulates selectors and domain-specific actions
- Pages are injected into steps as PyTest fixtures

## Fixture Hierarchy

```
browser (session scope)
  └── browser_context (function scope)
        └── page (function scope)
              ├── login_page
              ├── inventory_page
              ├── cart_page
              └── checkout_page
```

- **browser** -- Single instance for the entire test session
- **browser_context** -- Fresh isolated context per test scenario (cookies, storage cleared)
- **page** -- New tab per test, ensures clean state
- **POM fixtures** -- Instantiated from the current page, injected into step definitions

## Reporting Flow

1. Tests execute via `pytest` with `pytest-bdd` collecting scenarios
2. On failure, the root `conftest.py` hook captures a Playwright screenshot
3. Screenshots are attached to the `pytest-html` report
4. Reports are written to `reports/` directory

## Docker Execution

The `Dockerfile` uses the official Playwright Python image which includes pre-installed browsers. The `docker-compose.yml` mounts `./reports` as a volume so HTML reports persist after the container exits.

## CI Pipeline

GitHub Actions runs on push/PR to `main`:

1. Matrix strategy: Chromium + Firefox
2. Python + pip dependency caching
3. Playwright browser installation
4. Test execution with HTML report generation
5. Report upload as downloadable artifact
