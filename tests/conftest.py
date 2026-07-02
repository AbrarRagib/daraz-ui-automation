"""Shared pytest fixtures and hooks.

Builds on ``pytest-playwright`` fixtures (``page``, ``context``, ``browser``),
exposes ready-to-use page objects, and attaches a screenshot to the report on
any test failure.
"""
from __future__ import annotations

import pytest
from playwright.sync_api import Page

from config.config import settings
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.registration_page import RegistrationPage


# --- Browser / context configuration --------------------------------------
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1366, "height": 768},
        "locale": "en-US",
        "user_agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": settings.HEADLESS,
        "slow_mo": settings.SLOW_MO,
    }


# --- Page-object fixtures --------------------------------------------------
@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page).load()


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def registration_page(page: Page) -> RegistrationPage:
    return RegistrationPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.fixture
def profile_page(page: Page) -> ProfilePage:
    return ProfilePage(page)


# --- Failure screenshot -> report attachment -------------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to Allure (if installed) when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            try:
                import allure  # optional dependency

                allure.attach(
                    page.screenshot(),
                    name="failure-screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:  # noqa: BLE001 - reporting must never break a run
                pass
