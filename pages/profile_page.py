"""User profile / account management page object.

Requires an authenticated session; the related test is skipped by default.
"""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class ProfilePage(BasePage):
    PROFILE_PATH = "/user/account/profile"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.name_field: Locator = page.locator("input[name='firstName'], input[type='text']").first
        self.email_field: Locator = page.locator("input[name='email'], input[type='email']").first
        self.save_button: Locator = page.get_by_role("button", name="Save").first

    def load(self) -> "ProfilePage":
        self.open(self.PROFILE_PATH)
        self.page.wait_for_load_state("domcontentloaded")
        return self

    def is_profile_form_visible(self) -> bool:
        return self.is_visible(self.name_field) or self.is_visible(self.email_field)
