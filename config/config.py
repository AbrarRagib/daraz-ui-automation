"""Central, environment-driven configuration.

All secrets (email/password) live only in a git-ignored `.env` file loaded here
via python-dotenv. Nothing sensitive is ever committed.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"


@dataclass(frozen=True)
class Config:
    """Immutable test configuration."""

    # Application under test
    BASE_URL: str = os.getenv("DARAZ_BASE_URL", "https://www.daraz.com.bd")

    # Credentials (optional; only for auth flows)
    EMAIL: str = os.getenv("DARAZ_EMAIL", "")
    PASSWORD: str = os.getenv("DARAZ_PASSWORD", "")

    # Timeouts (ms)
    DEFAULT_TIMEOUT: int = int(os.getenv("DARAZ_TIMEOUT", "30000"))
    NAVIGATION_TIMEOUT: int = int(os.getenv("DARAZ_NAV_TIMEOUT", "45000"))

    # Runtime
    HEADLESS: bool = os.getenv("DARAZ_HEADLESS", "true").lower() == "true"
    SLOW_MO: int = int(os.getenv("DARAZ_SLOW_MO", "0"))

    # Feature flags for flows blocked by bot-protection on the live site
    RUN_AUTH_TESTS: bool = os.getenv("RUN_AUTH_TESTS", "false").lower() == "true"
    RUN_CHECKOUT_TESTS: bool = os.getenv("RUN_CHECKOUT_TESTS", "false").lower() == "true"

    @property
    def has_credentials(self) -> bool:
        return bool(self.EMAIL) and bool(self.PASSWORD)


settings = Config()
