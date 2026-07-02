# Sample Bug Reports

Illustrative defects in the format used during this project, showing clear
reproduction steps and regression verification. (Examples for portfolio
demonstration.)

---

## BUG-001 — Search returns no results for a valid product term

**Module:** Search
**Severity:** Major · **Priority:** P2
**Environment:** Chrome 124, Windows 11, https://www.daraz.com.bd

**Steps to Reproduce**
1. Open the home page.
2. Type a valid product term (e.g. "keyboard") into the search box.
3. Press Enter.

**Expected:** A results grid with one or more products.
**Actual:** Results grid renders empty with no "no results" messaging.

**Evidence:** `reports/` screenshot auto-captured on test failure.
**Status:** Fixed → **Verified via regression** (`test_search_various_terms`).

---

## BUG-002 — Cart quantity update does not refresh subtotal

**Module:** Cart
**Severity:** Major · **Priority:** P2
**Environment:** Firefox 126, Windows 11

**Steps to Reproduce**
1. Add a product to the cart.
2. Increase the item quantity using the "+" control.

**Expected:** Subtotal recalculates to reflect the new quantity.
**Actual:** Line quantity increases but the subtotal stays unchanged until reload.

**Status:** Open · **Regression guard:** `test_update_quantity_controls_present`.

---

## BUG-003 — Login form accepts submission with empty fields

**Module:** Login
**Severity:** Minor · **Priority:** P3
**Environment:** Edge 124, Windows 11

**Steps to Reproduce**
1. Open the login page.
2. Leave both fields empty and click LOGIN.

**Expected:** Inline validation error; no navigation.
**Actual:** Button briefly spins before showing a generic error.

**Status:** Fixed → **Verified** (`test_invalid_login_shows_error`, data-driven CSV).
