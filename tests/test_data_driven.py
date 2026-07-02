"""Data-driven tests sourcing input from JSON and Excel.

Demonstrates the Playwright/Python equivalent of a TestNG @DataProvider by
feeding external data files into ``pytest.mark.parametrize``.
"""
from __future__ import annotations

import pytest

from pages.home_page import HomePage
from utils.data_reader import read_excel, read_json

# --- JSON-driven -----------------------------------------------------------
_json_terms = read_json("search_terms.json")["search_terms"]


@pytest.mark.data_driven
@pytest.mark.parametrize("term", _json_terms)
def test_search_from_json_data(home_page: HomePage, term: str) -> None:
    results = home_page.search_for(term)
    assert results.result_count() > 0, f"No results for JSON term '{term}'"


# --- Excel-driven ----------------------------------------------------------
_excel_rows = read_excel("products.xlsx", sheet="Products")


@pytest.mark.data_driven
@pytest.mark.parametrize("row", _excel_rows, ids=lambda r: str(r["search_term"]))
def test_search_from_excel_data(home_page: HomePage, row: dict) -> None:
    term = str(row["search_term"])
    min_expected = int(row["min_expected_results"])
    results = home_page.search_for(term)
    assert results.result_count() >= min_expected, (
        f"'{term}' returned fewer than {min_expected} results"
    )
