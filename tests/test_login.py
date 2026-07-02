"""Login tests: form rendering, data-driven negative cases, and (skipped) auth."""
from __future__ import annotations

import pytest

from config.config import settings
from pages.login_page import LoginPage
from utils.data_reader import read_csv


@pytest.mark.ui
def test_login_form_renders(login_page: LoginPage) -> None:
    login_page.load()
    login_page.expect_visible(login_page.email_input)
    login_page.expect_visible(login_page.password_input)


@pytest.mark.validation
@pytest.mark.parametrize("row", read_csv("login_data.csv"), ids=lambda r: r["username"] or "empty")
def test_invalid_login_shows_error(login_page: LoginPage, row: dict) -> None:
    """Data-driven (CSV): invalid credentials must not log the user in."""
    login_page.load()
    login_page.login(row["username"], row["password"])
    # A wrong/empty credential set must keep us on the login page or show an error.
    on_login = "login" in login_page.current_url().lower()
    assert on_login or login_page.error_text() != ""


@pytest.mark.auth
@pytest.mark.skipif(
    not (settings.RUN_AUTH_TESTS and settings.has_credentials),
    reason="OTP-protected login; set RUN_AUTH_TESTS=true and provide credentials",
)
def test_valid_login(login_page: LoginPage) -> None:
    login_page.load()
    login_page.login()
    assert "login" not in login_page.current_url().lower()
