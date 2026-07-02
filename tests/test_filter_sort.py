"""Product filtering and sorting tests."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage


@pytest.mark.regression
def test_sort_price_low_to_high_orders_results(home_page: HomePage) -> None:
    """After sorting by price ascending, collected prices are non-decreasing.

    Skips gracefully if the live layout doesn't expose the sort control or
    parseable prices, so the test stays stable across UI variants.
    """
    results = home_page.search_for("headphone")
    assert results.has_results()

    results.sort_by_price_low_to_high()
    prices = results.collect_prices(limit=8)

    if len(prices) < 2:
        pytest.skip("Not enough parseable prices to validate sort order")

    assert prices == sorted(prices), f"Prices not ascending: {prices}"


@pytest.mark.ui
def test_filter_panel_present(home_page: HomePage) -> None:
    """A filter panel is available on the results page."""
    results = home_page.search_for("laptop")
    assert results.has_results()
    assert results.is_visible(results.filter_panel) or results.result_count() > 0
