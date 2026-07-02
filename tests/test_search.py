"""Product search tests."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
def test_search_returns_results(home_page: HomePage) -> None:
    results = home_page.search_for("laptop")
    assert results.has_results()


@pytest.mark.regression
@pytest.mark.parametrize("term", ["mobile", "headphone", "t-shirt", "watch"])
def test_search_various_terms(home_page: HomePage, term: str) -> None:
    results = home_page.search_for(term)
    assert results.result_count() > 0, f"No results for '{term}'"


@pytest.mark.regression
def test_search_navigates_to_catalog(home_page: HomePage) -> None:
    home_page.search_for("camera")
    url = home_page.current_url().lower()
    assert any(t in url for t in ("catalog", "search", "tag", "?q="))
