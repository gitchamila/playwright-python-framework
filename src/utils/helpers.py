"""Shared utility functions for the test framework."""

import os
from datetime import datetime, timezone


def timestamp_string() -> str:
    """Return a UTC timestamp string suitable for filenames."""
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")


def ensure_directory(path: str) -> str:
    """Create directory if it does not exist and return its path."""
    os.makedirs(path, exist_ok=True)
    return path
