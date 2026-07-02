"""Search results page: product grid, sorting, and filtering."""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import log


class SearchResultsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.product_cards: Locator = page.locator(
            "[data-qa-locator='product-item'], .Bm3ON, a[href*='/products/']"
        )
        self.product_titles: Locator = page.locator("[data-qa-locator='product-item'] .RfADt, .title--wFj93")
        self.product_prices: Locator = page.locator(".aBrP0 .ooOxS, .currency--GVKjl, [class*='price']")
        # Sort controls
        self.sort_best_match: Locator = page.get_by_text("Best Match", exact=False).first
        self.sort_price_low_high: Locator = page.get_by_text("Price: Low to High", exact=False).first
        self.sort_price_high_low: Locator = page.get_by_text("Price: High to Low", exact=False).first
        # Filter controls (left rail)
        self.filter_panel: Locator = page.locator("[class*='filter'], #filterPanel").first

    def result_count(self) -> int:
        self.page.wait_for_load_state("domcontentloaded")
        count = self.product_cards.count()
        log.info("Found %d product cards", count)
        return count

    def has_results(self) -> bool:
        return self.result_count() > 0

    def sort_by_price_low_to_high(self) -> None:
        if self.is_visible(self.sort_price_low_high):
            self.click(self.sort_price_low_high)
            self.page.wait_for_load_state("domcontentloaded")

    def collect_prices(self, limit: int = 10) -> list[float]:
        """Return the first ``limit`` numeric prices for sort validation."""
        self.page.wait_for_load_state("domcontentloaded")
        prices: list[float] = []
        count = min(self.product_prices.count(), limit)
        for i in range(count):
            raw = self.product_prices.nth(i).inner_text()
            digits = "".join(ch for ch in raw if ch.isdigit() or ch == ".")
            if digits:
                try:
                    prices.append(float(digits))
                except ValueError:
                    continue
        log.info("Collected prices: %s", prices)
        return prices

    def open_first_result(self):
        first = self.product_cards.first
        first.wait_for(state="visible")
        from pages.product_page import ProductPage
        try:
            with self.page.context.expect_page() as new_page_info:
                first.click()
            new_page = new_page_info.value
            new_page.wait_for_load_state("domcontentloaded")
            return ProductPage(new_page)
        except Exception:
            self.page.wait_for_load_state("domcontentloaded")
            return ProductPage(self.page)
