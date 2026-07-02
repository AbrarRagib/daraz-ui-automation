"""Order confirmation page object (post-order success screen).

Reached only in a real authenticated purchase, which this suite does not
perform. Modeled for completeness and used by the skipped checkout e2e test.
"""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class OrderConfirmationPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.success_message: Locator = page.get_by_text("Order Placed", exact=False).first
        self.order_number: Locator = page.locator("[class*='order-number'], [class*='order-id']").first

    def is_confirmed(self) -> bool:
        return self.is_visible(self.success_message)

    def get_order_number(self) -> str:
        return self.text_of(self.order_number) if self.is_visible(self.order_number) else ""
