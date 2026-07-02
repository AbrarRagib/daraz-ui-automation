"""User profile / account management tests (auth-gated)."""
from __future__ import annotations

import pytest

from config.config import settings
from pages.profile_page import ProfilePage


@pytest.mark.auth
@pytest.mark.skipif(
    not (settings.RUN_AUTH_TESTS and settings.has_credentials),
    reason="Profile management needs an authenticated session; disabled by default",
)
def test_profile_form_loads(profile_page: ProfilePage) -> None:
    profile_page.load()
    assert profile_page.is_profile_form_visible()
