"""Home page object: header, search, cart, and top navigation."""
from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.search_results_page import SearchResultsPage
from utils.logger import log


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.logo: Locator = page.locator(".lzd-logo, [class*='logo'] img, a[href*='daraz'] img").first
        self.search_input: Locator = page.get_by_placeholder("Search in Daraz")
        self.search_button: Locator = page.locator("[class*='search'] button, button[type='submit']").first
        self.cart_icon: Locator = page.locator("a[href*='cart']").first
        self.account_link: Locator = page.get_by_text("Account", exact=False).first
        self.become_seller_link: Locator = page.get_by_text("BECOME A SELLER", exact=False)
        self.help_support_link: Locator = page.get_by_text("HELP & SUPPORT", exact=False)
        self.flash_sale_section: Locator = page.get_by_text("Flash Sale", exact=False).first
        # Category menu links used by navigation tests
        self.nav_links: Locator = page.locator("a[href*='daraz.com.bd']")

    def load(self) -> "HomePage":
        self.open("/")
        self.close_popup_if_present()
        return self

    def search_for(self, term: str) -> SearchResultsPage:
        log.info("Searching for '%s'", term)
        self.type_text(self.search_input, term)
        self.search_input.press("Enter")
        self.page.wait_for_load_state("domcontentloaded")
        return SearchResultsPage(self.page)

    def go_to_cart(self) -> None:
        self.click(self.cart_icon)
        self.page.wait_for_load_state("domcontentloaded")

    def nav_link_count(self) -> int:
        return self.nav_links.count()
