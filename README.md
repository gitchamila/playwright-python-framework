# Playwright Python BDD Test Automation Framework

A professional test automation framework built with **Playwright**, **Pytest-BDD**, and the **Page Object Model** pattern. Tests are written in Gherkin (Cucumber-style) feature files targeting the [SauceDemo](https://www.saucedemo.com) e-commerce application.

## Highlights

- **BDD / Gherkin** -- Business-readable feature files with Scenario Outlines for data-driven testing
- **Page Object Model** -- Clean separation between test logic and browser interactions
- **PyTest Fixtures** -- Session-scoped browser, function-scoped pages, and injectable POM instances
- **HTML Reporting** -- Rich pytest-html reports with screenshot-on-failure
- **Docker** -- Single command execution via `docker-compose`
- **CI/CD** -- GitHub Actions pipeline with multi-browser matrix (Chromium + Firefox)

## Project Structure

```
├── src/
│   ├── pages/              # Page Object Model classes
│   ├── config/             # Environment-driven settings
│   └── utils/              # Shared helpers
├── tests/
│   ├── features/           # Gherkin .feature files
│   ├── step_defs/          # Step definitions (glue code)
│   └── conftest.py         # PyTest fixtures
├── reports/                # HTML test reports (generated)
├── docs/                   # Project documentation
├── .github/workflows/      # CI pipeline
├── Dockerfile
├── docker-compose.yml
└── conftest.py             # Root conftest (reporting hooks)
```

## Prerequisites

- Python 3.10+
- pip

## Setup

```bash
# Clone the repository
git clone <repo-url>
cd playwright-python-framework

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install --with-deps chromium

# Copy environment config
cp .env.example .env
```

## Running Tests

### Local execution

```bash
# Run all tests
pytest

# Run only smoke tests
pytest -m smoke

# Run only regression tests
pytest -m regression

# Run a specific feature
pytest tests/step_defs/test_login.py -v

# Run in headed mode (watch the browser)
HEADLESS=false pytest -v
```

### Docker execution

```bash
# Build and run
docker-compose up --build

# Reports are available in ./reports/ after the run
```

### CI / GitHub Actions

Tests run automatically on push to `main` and on pull requests. The pipeline:

1. Runs tests against Chromium and Firefox in parallel
2. Generates HTML reports
3. Uploads reports as downloadable artifacts

## Test Reports

After a run, open `reports/report.html` in your browser. Failed tests include full-page screenshots.

## Configuration

All settings are driven by environment variables (see `.env.example`):

| Variable            | Default                        | Description               |
| ------------------- | ------------------------------ | ------------------------- |
| `BASE_URL`          | `https://www.saucedemo.com`    | Application URL           |
| `BROWSER`           | `chromium`                     | Browser engine            |
| `HEADLESS`          | `true`                         | Run headless              |
| `TIMEOUT`           | `30000`                        | Default timeout (ms)      |
| `STANDARD_USER`     | `standard_user`                | Test username             |
| `STANDARD_PASSWORD` | `secret_sauce`                 | Test password             |

## Architecture

```
Feature Files (Gherkin)  -->  Step Definitions  -->  Page Objects  -->  Playwright Browser
     (what to test)           (glue code)           (how to interact)     (execution)
```

See [docs/architecture.md](docs/architecture.md) for the full diagram and explanation.

## Documentation

- [Architecture](docs/architecture.md) -- Framework design and layer explanation
- [BDD Guide](docs/bdd-guide.md) -- How to write features, steps, and extend the framework
- [Changelog](docs/changelog.md) -- Change history
- [Overview](docs/overview.md) -- Documentation index

## License

This project is for educational and portfolio purposes.
