"""Cart page: line items, quantity updates, removal, and totals."""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import log


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_items: Locator = page.locator("[class*='cart-item'], [class*='item-content']")
        self.quantity_inputs: Locator = page.locator(".next-input-group input, input[type='number']")
        self.quantity_plus_buttons: Locator = page.locator(".next-number-picker-handler-up, [class*='plus']")
        self.remove_buttons: Locator = page.get_by_text("Delete", exact=False)
        self.subtotal: Locator = page.locator("[class*='subtotal'], [class*='total-price']").first
        self.checkout_button: Locator = page.get_by_role("button", name="Proceed to Checkout").first
        self.empty_cart_message: Locator = page.get_by_text("cart is empty", exact=False)

    def load(self) -> "CartPage":
        self.open("/cart")
        self.page.wait_for_load_state("domcontentloaded")
        return self

    def item_count(self) -> int:
        self.page.wait_for_load_state("domcontentloaded")
        count = self.cart_items.count()
        log.info("Cart item count: %d", count)
        return count

    def is_empty(self) -> bool:
        return self.is_visible(self.empty_cart_message, timeout=3000) or self.item_count() == 0

    def increase_first_item_quantity(self) -> None:
        if self.quantity_plus_buttons.count() > 0:
            self.click(self.quantity_plus_buttons.first)
            self.page.wait_for_timeout(1000)

    def remove_first_item(self) -> None:
        if self.remove_buttons.count() > 0:
            self.click(self.remove_buttons.first)
            self.page.wait_for_timeout(1000)

    def get_subtotal_text(self) -> str:
        return self.text_of(self.subtotal)
