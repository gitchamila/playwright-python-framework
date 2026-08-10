"""
Root conftest – pytest-html reporting hooks and screenshot-on-failure.

This file lives at the project root so pytest picks it up automatically
regardless of which test path is executed.
"""

import os

import pytest

from src.config.settings import settings
from src.utils.helpers import ensure_directory


# ---------------------------------------------------------------------------
# pytest-html hooks
# ---------------------------------------------------------------------------

def pytest_configure(config):
    """Ensure the report directory exists before the run starts."""
    ensure_directory(settings.REPORT_DIR)

    config.stash["metadata"] = {
        "Base URL": settings.BASE_URL,
        "Browser": settings.BROWSER,
        "Headless": str(settings.HEADLESS),
    }


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the HTML report when a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            screenshot_dir = ensure_directory(
                os.path.join(settings.REPORT_DIR, "screenshots")
            )
            screenshot_path = os.path.join(
                screenshot_dir, f"{item.nodeid.replace('::', '_')}.png"
            )
            try:
                page.screenshot(path=screenshot_path, full_page=True)

                if hasattr(report, "extras"):
                    extras = report.extras
                else:
                    extras = []

                extras.append(pytest.html.extras.image(screenshot_path))
                report.extras = extras
            except Exception:
                pass
