"""Login page object.

Daraz guards sign-in with OTP / slider-captcha, so live automated login is not
reliably repeatable. This models the flow; the authenticated test is skipped by
default (see tests/test_login.py).
"""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from config.config import settings
from pages.base_page import BasePage
from utils.logger import log


class LoginPage(BasePage):
    LOGIN_PATH = "/user/login"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.email_input: Locator = page.locator("input[name='loginName'], input[type='text']").first
        self.password_input: Locator = page.locator("input[type='password']").first
        self.submit_button: Locator = page.get_by_role("button", name="LOGIN").first
        self.error_message: Locator = page.locator(".mod-error, [class*='error-message'], [class*='error']").first

    def load(self) -> "LoginPage":
        self.open(self.LOGIN_PATH)
        self.page.wait_for_load_state("domcontentloaded")
        self.close_popup_if_present()
        return self

    def login(self, email: str | None = None, password: str | None = None) -> None:
        email = email or settings.EMAIL
        password = password or settings.PASSWORD
        log.info("Attempting login as %s", email or "<none>")
        self.type_text(self.email_input, email)
        self.type_text(self.password_input, password)
        self.click(self.submit_button)
        self.page.wait_for_load_state("domcontentloaded")

    def error_text(self) -> str:
        return self.text_of(self.error_message) if self.is_visible(self.error_message) else ""
