"""BasePage: shared actions, waits, and helpers for every page object."""
from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from config.config import settings
from utils.logger import log


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page.set_default_timeout(settings.DEFAULT_TIMEOUT)
        self.page.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT)

    # --- Navigation -------------------------------------------------------
    def open(self, path: str = "") -> None:
        url = f"{settings.BASE_URL}{path}"
        log.info("Navigating to %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    def reload(self) -> None:
        self.page.reload(wait_until="domcontentloaded")

    def current_url(self) -> str:
        return self.page.url

    def get_title(self) -> str:
        return self.page.title()

    # --- Interactions -----------------------------------------------------
    def click(self, locator: Locator) -> None:
        locator.wait_for(state="visible")
        locator.click()

    def type_text(self, locator: Locator, text: str) -> None:
        locator.wait_for(state="visible")
        locator.fill(text)

    def text_of(self, locator: Locator) -> str:
        locator.wait_for(state="visible")
        return locator.inner_text().strip()

    def is_visible(self, locator: Locator, timeout: int = 5000) -> bool:
        try:
            return locator.is_visible(timeout=timeout)
        except Exception:  # noqa: BLE001
            return False

    # --- Assertions -------------------------------------------------------
    def expect_visible(self, locator: Locator) -> None:
        expect(locator).to_be_visible()

    def expect_text_contains(self, locator: Locator, fragment: str) -> None:
        expect(locator).to_contain_text(fragment)

    # --- Utilities --------------------------------------------------------
    def close_popup_if_present(self) -> None:
        """Dismiss Daraz's first-load promo/overlay if it appears."""
        for selector in (".next-dialog-close", "button[aria-label='Close']", "[class*='close-btn']"):
            try:
                el = self.page.locator(selector).first
                if el.is_visible(timeout=1500):
                    el.click(timeout=1500)
                    log.info("Dismissed popup via '%s'", selector)
                    return
            except Exception:  # noqa: BLE001
                continue
