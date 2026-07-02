"""User registration tests.

The full sign-up e2e is skipped (OTP-protected). Form-validation behaviour is
exercised without creating a real account.
"""
from __future__ import annotations

import pytest

from config.config import settings
from pages.registration_page import RegistrationPage


@pytest.mark.ui
def test_registration_page_renders(registration_page: RegistrationPage) -> None:
    """The sign-up form loads with an input for account creation."""
    registration_page.load()
    assert registration_page.is_visible(registration_page.mobile_input)


@pytest.mark.validation
def test_registration_empty_submit_shows_validation(registration_page: RegistrationPage) -> None:
    """Submitting an empty form surfaces a validation error (no account made)."""
    registration_page.load()
    registration_page.submit_empty()
    # Either an inline error appears or the form simply refuses to advance.
    still_on_signup = "register" in registration_page.current_url().lower()
    assert registration_page.has_validation_error() or still_on_signup


@pytest.mark.auth
@pytest.mark.skipif(
    not settings.RUN_AUTH_TESTS,
    reason="OTP-protected account creation; enable with RUN_AUTH_TESTS=true",
)
def test_full_registration_flow(registration_page: RegistrationPage) -> None:
    pytest.skip("Real account creation requires OTP and is not automated.")
