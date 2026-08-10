"""
Application configuration loaded from environment variables.

All configurable values are read from environment variables with sensible
defaults for the SauceDemo test application. Copy .env.example to .env
and adjust values as needed.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Centralised configuration for the test framework."""

    BASE_URL: str = os.getenv("BASE_URL", "https://www.saucedemo.com")
    BROWSER: str = os.getenv("BROWSER", "chromium")
    HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "false"
    TIMEOUT: int = int(os.getenv("TIMEOUT", "30000"))

    STANDARD_USER: str = os.getenv("STANDARD_USER", "standard_user")
    STANDARD_PASSWORD: str = os.getenv("STANDARD_PASSWORD", "secret_sauce")

    REPORT_DIR: str = os.getenv("REPORT_DIR", "reports")


settings = Settings()
