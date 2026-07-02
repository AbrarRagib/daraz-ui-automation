"""Registration (sign-up) page object.

Real account creation triggers OTP verification, so the end-to-end test is
skipped by default. Field-level form-validation checks still run.
"""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import log


class RegistrationPage(BasePage):
    SIGNUP_PATH = "/user/register"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.mobile_input: Locator = page.locator(
            "input[name='mobile'], input[type='tel'], input[type='text']"
        ).first
        self.password_input: Locator = page.locator("input[type='password']").first
        self.signup_button: Locator = page.get_by_role("button", name="SIGN UP").first
        self.validation_error: Locator = page.locator(".mod-error, [class*='error']").first

    def load(self) -> "RegistrationPage":
        self.open(self.SIGNUP_PATH)
        self.page.wait_for_load_state("domcontentloaded")
        self.close_popup_if_present()
        return self

    def submit_empty(self) -> None:
        """Submit with no input to trigger form validation."""
        log.info("Submitting empty registration form to trigger validation")
        if self.is_visible(self.signup_button):
            self.click(self.signup_button)

    def has_validation_error(self) -> bool:
        return self.is_visible(self.validation_error, timeout=4000)
