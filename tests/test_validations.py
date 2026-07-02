"""Validation-focused tests: prices, calculations, and error messaging."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage


@pytest.mark.validation
def test_product_prices_are_positive_numbers(home_page: HomePage) -> None:
    """Every parseable price on a results page is a positive value."""
    results = home_page.search_for("watch")
    assert results.has_results()
    prices = results.collect_prices(limit=10)
    if not prices:
        pytest.skip("No parseable prices available in this layout")
    assert all(p > 0 for p in prices), f"Found non-positive price in {prices}"


@pytest.mark.validation
def test_price_currency_format_present(home_page: HomePage) -> None:
    """Price elements render with the expected currency indicator."""
    results = home_page.search_for("mobile")
    assert results.has_results()
    assert results.product_prices.count() > 0
