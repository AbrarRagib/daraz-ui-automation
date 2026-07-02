"""Home page smoke + UI element validation tests."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage
from utils.assertions import SoftAssert


@pytest.mark.smoke
def test_homepage_title(home_page: HomePage) -> None:
    assert "daraz" in home_page.get_title().lower()


@pytest.mark.smoke
def test_search_box_visible(home_page: HomePage) -> None:
    home_page.expect_visible(home_page.search_input)


@pytest.mark.smoke
def test_cart_icon_visible(home_page: HomePage) -> None:
    home_page.expect_visible(home_page.cart_icon)


@pytest.mark.ui
@pytest.mark.validation
def test_key_ui_elements_present(home_page: HomePage) -> None:
    """Validate multiple header UI elements in one pass (soft assertions)."""
    sa = SoftAssert()
    sa.check(home_page.is_visible(home_page.search_input), "Search input visible")
    sa.check(home_page.is_visible(home_page.cart_icon), "Cart icon visible")
    sa.check(home_page.is_visible(home_page.become_seller_link), "Become-a-seller link visible")
    sa.check(home_page.is_visible(home_page.help_support_link), "Help & support link visible")
    sa.check(home_page.is_visible(home_page.flash_sale_section), "Flash sale section visible")
    sa.assert_all()
