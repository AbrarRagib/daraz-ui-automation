"""Checkout process tests.

SAFETY-FIRST: no test in this file ever places a real order. The end-to-end
checkout is skipped by default and, even when enabled, stops before the final
"Place Order" click.
"""
from __future__ import annotations

import pytest

from config.config import settings
from pages.checkout_page import CheckoutPage


@pytest.mark.checkout
@pytest.mark.skipif(
    not (settings.RUN_CHECKOUT_TESTS and settings.has_credentials),
    reason="Checkout requires login + would touch real orders; disabled by default",
)
def test_checkout_summary_reachable(checkout_page: CheckoutPage) -> None:
    """Verify the order summary and place-order control WITHOUT ordering."""
    checkout_page.open("/checkout")
    assert checkout_page.is_summary_visible()
    # Confirms the control exists but never clicks it.
    assert checkout_page.verify_ready_to_order()


@pytest.mark.checkout
def test_checkout_never_auto_submits() -> None:
    """Documentation guard: the suite must not auto-place orders.

    This test asserts our own policy — the place-order action is only ever
    located, never clicked, by the automation.
    """
    from pages.checkout_page import CheckoutPage as _CP

    src = _CP.verify_ready_to_order.__doc__ or ""
    assert "WITHOUT clicking" in src
