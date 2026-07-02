"""Product detail page: title, price, quantity, and cart actions."""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import log


class ProductPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title: Locator = page.locator(".pdp-mod-product-badge-title, h1").first
        self.price: Locator = page.locator(".pdp-price, .pdp-product-price, [class*='price']").first
        self.rating: Locator = page.locator(".pdp-review-summary, [class*='rating']").first
        self.quantity_input: Locator = page.locator(".next-input-group input, input[type='number']").first
        self.quantity_plus: Locator = page.locator(".next-number-picker-handler-up, [class*='plus']").first
        self.add_to_cart_button: Locator = page.get_by_role("button", name="Add to Cart").first
        self.buy_now_button: Locator = page.get_by_role("button", name="Buy Now").first

    def get_title_text(self) -> str:
        text = self.text_of(self.title)
        log.info("Product title: %s", text)
        return text

    def get_price_text(self) -> str:
        return self.text_of(self.price)

    def increase_quantity(self) -> None:
        if self.is_visible(self.quantity_plus):
            self.click(self.quantity_plus)

    def add_to_cart(self) -> None:
        log.info("Clicking Add to Cart")
        self.click(self.add_to_cart_button)
