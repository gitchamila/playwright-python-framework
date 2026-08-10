# Changelog

All notable changes to this project are documented here.

- [Added]: Initial project scaffold -- directory structure, requirements.txt, .env.example, .gitignore, pytest.ini (chamilastraker, 2026-02-16)
- [Added]: Configuration module (src/config/settings.py) with environment-variable-driven settings (chamilastraker, 2026-02-16)
- [Added]: Page Object Model -- BasePage, LoginPage, InventoryPage, CartPage, CheckoutPage (chamilastraker, 2026-02-16)
- [Added]: PyTest fixtures for browser lifecycle, context isolation, page objects, and authenticated sessions (chamilastraker, 2026-02-16)
- [Added]: Gherkin feature files -- login.feature, inventory.feature, cart.feature, checkout.feature with Scenario Outlines (chamilastraker, 2026-02-16)
- [Added]: Pytest-BDD step definitions with shared steps in conftest and per-feature test files (chamilastraker, 2026-02-16)
- [Added]: pytest-html reporting with screenshot-on-failure attachment (chamilastraker, 2026-02-16)
- [Added]: Dockerfile using official Playwright Python image and docker-compose.yml with report volume mount (chamilastraker, 2026-02-16)
- [Added]: GitHub Actions CI pipeline with Chromium/Firefox matrix and artifact upload (chamilastraker, 2026-02-16)
- [Added]: Documentation -- README.md, architecture.md, bdd-guide.md, overview.md (chamilastraker, 2026-02-16)
- [Fixed]: URL matching in BasePage.wait_for_url_contains to use regex instead of glob for correct inventory.html matching (chamilastraker, 2026-02-16)
- [Fixed]: Empty-string step matching -- used dedicated steps for empty fields in login.feature and regex parser for checkout.feature Scenario Outline (chamilastraker, 2026-02-16)
- [Fixed]: Typo in login.feature locked-out user error message (sadance -> sadface) (chamilastraker, 2026-02-16)
- [Changed]: Browser context updated to full-screen mode using --start-maximized and no_viewport for headed runs (chamilastraker, 2026-02-16)
