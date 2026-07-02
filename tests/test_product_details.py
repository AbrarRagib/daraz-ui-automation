"""Product-details verification tests."""
from __future__ import annotations

import pytest

from pages.home_page import HomePage
from utils.assertions import SoftAssert


@pytest.mark.regression
def test_product_details_are_shown(home_page: HomePage) -> None:
    """Open a product and validate its core details render (soft assertions)."""
    results = home_page.search_for("keyboard")
    assert results.has_results()

    product = results.open_first_result()
    sa = SoftAssert()
    sa.check(bool(product.get_title_text()), "Product has a title")
    sa.check(product.is_visible(product.price), "Product shows a price")
    sa.check(product.is_visible(product.add_to_cart_button), "Add-to-Cart button present")
    sa.assert_all()
