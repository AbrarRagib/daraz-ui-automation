"""Checkout page object.

SAFETY: This framework never places a real order. Checkout tests are skipped by
default and, even when enabled, stop *before* the final "Place Order" click.
The page object models the address / summary / place-order elements only so the
flow can be verified up to the confirmation step.
"""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import log


class CheckoutPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.address_section: Locator = page.locator("[class*='address'], [class*='shipping']").first
        self.order_summary: Locator = page.locator("[class*='order-summary'], [class*='summary']").first
        self.grand_total: Locator = page.locator("[class*='grand-total'], [class*='total']").first
        # Intentionally located but never clicked by automated tests.
        self.place_order_button: Locator = page.get_by_role("button", name="Place Order").first

    def is_summary_visible(self) -> bool:
        return self.is_visible(self.order_summary)

    def get_grand_total_text(self) -> str:
        return self.text_of(self.grand_total) if self.is_visible(self.grand_total) else ""

    def verify_ready_to_order(self) -> bool:
        """Confirm the place-order control exists WITHOUT clicking it."""
        ready = self.is_visible(self.place_order_button)
        log.info("Checkout ready (place-order visible, not clicked): %s", ready)
        return ready
