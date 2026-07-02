"""Navigation and link-integrity tests."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage


@pytest.mark.ui
def test_on_daraz_bd_domain(home_page: HomePage) -> None:
    assert "daraz.com.bd" in home_page.current_url()


@pytest.mark.ui
def test_header_cart_navigation(home_page: HomePage) -> None:
    home_page.go_to_cart()
    assert "cart" in home_page.current_url().lower()


@pytest.mark.regression
def test_navigation_links_exist(home_page: HomePage) -> None:
    """The home page exposes multiple internal navigation links."""
    assert home_page.nav_link_count() > 0


@pytest.mark.regression
def test_reload_keeps_page_functional(home_page: HomePage) -> None:
    home_page.reload()
    home_page.close_popup_if_present()
    home_page.expect_visible(home_page.search_input)
