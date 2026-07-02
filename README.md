# Daraz UI Automation — Playwright + Python

[![Playwright Tests](https://github.com/YOUR_USERNAME/daraz-ui-automation/actions/workflows/playwright.yml/badge.svg)](https://github.com/YOUR_USERNAME/daraz-ui-automation/actions/workflows/playwright.yml)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-1.44-2EAD33.svg)](https://playwright.dev/python/)
[![pytest](https://img.shields.io/badge/pytest-8.2-0A9EDC.svg)](https://docs.pytest.org/)
[![Allure](https://img.shields.io/badge/report-Allure-FF6F61.svg)](https://allurereport.org/)
[![Pattern](https://img.shields.io/badge/pattern-Page%20Object%20Model-orange.svg)](#project-structure)

End-to-end **UI test automation framework** for the [Daraz Bangladesh](https://www.daraz.com.bd)
e-commerce site, built with **Playwright** and **Python** using the **Page Object Model**.
Covers the full shopper journey — registration, login, search, filtering/sorting, product
details, cart, checkout, and profile — with data-driven testing, cross-browser execution,
rich reporting, and CI/CD.

> A portfolio project demonstrating a production-style QA / SDET automation framework.

---

## What this project demonstrates (CV skill map)

| # | Skill area | How it's implemented here |
|---|------------|---------------------------|
| 1 | **Test Automation Development** | Playwright scripts, **Page Object Model**, reusable `BasePage` + utility methods, **pytest** for execution & assertions |
| 2 | **Functional Testing** | Registration, Login/Logout, Search, Filter & Sort, Product Details, Add to Cart, Update Qty, Remove Item, Checkout, Order Confirmation, Profile |
| 3 | **Validation Activities** | UI elements, form validation, error messages, product info, price checks, cart totals, order summary, navigation links (soft assertions) |
| 4 | **Cross-Browser Testing** | Chromium (Chrome), Firefox, WebKit, and **Microsoft Edge** (msedge channel) |
| 5 | **Data-Driven Testing** | External **CSV, JSON, and Excel** data via `pytest.mark.parametrize` (the Python/Playwright equivalent of TestNG `@DataProvider`) |
| 6 | **Reporting** | **pytest-html** (self-contained) + **Allure** reports, screenshots/videos/traces on failure |
| 7 | **Version Control** | Git + GitHub, clean structure, `.gitignore`, secrets kept out of the repo |
| 8 | **CI/CD** | **GitHub Actions** (cross-browser matrix) **and** a **`Jenkinsfile`** pipeline |
| 9 | **Bug Reporting** | `docs/BUG_REPORT_TEMPLATE.md` + `docs/SAMPLE_BUG_REPORTS.md` with reproduction steps |
| 10 | **Regression Testing** | `regression` marker + a suite run after feature changes; bugs mapped to regression guards |

> **Note on auth & checkout:** Registration, login, checkout, and profile flows are guarded on
> the live site by OTP/captcha, and the suite **never places a real order**. Those flows have
> full page objects and tests but are **skipped by default** (enable via env flags). This is the
> correct, honest way to automate a real production site — form-validation and public flows run
> for real; irreversible/protected actions are modeled but gated.

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Language | Python 3.11+ |
| Automation | Playwright |
| Runner / assertions | pytest, pytest-playwright |
| Data | openpyxl (Excel), csv, json |
| Reporting | pytest-html, allure-pytest |
| Parallelism | pytest-xdist |
| Config / secrets | python-dotenv |
| CI/CD | GitHub Actions + Jenkins |

---

## Project Structure

```
daraz-ui-automation/
├── config/
│   └── config.py                 # Env-driven settings + feature flags
├── pages/                        # Page Object Model
│   ├── base_page.py              # Shared actions, waits, popup handling
│   ├── home_page.py
│   ├── registration_page.py
│   ├── login_page.py
│   ├── search_results_page.py    # + sorting / filtering
│   ├── product_page.py
│   ├── cart_page.py              # qty update / remove / totals
│   ├── checkout_page.py          # never auto-places an order
│   ├── order_confirmation_page.py
│   └── profile_page.py
├── tests/
│   ├── conftest.py               # Fixtures + failure-screenshot hook
│   ├── test_home_page.py
│   ├── test_navigation.py
│   ├── test_search.py
│   ├── test_filter_sort.py
│   ├── test_product_details.py
│   ├── test_cart.py
│   ├── test_registration.py
│   ├── test_login.py             # + data-driven negative cases (CSV)
│   ├── test_checkout.py          # skipped; never orders
│   ├── test_profile.py
│   ├── test_validations.py       # prices / totals / formats
│   └── test_data_driven.py       # JSON + Excel driven
├── utils/
│   ├── logger.py
│   ├── data_reader.py            # CSV / JSON / Excel readers
│   └── assertions.py             # soft assertions
├── data/
│   ├── login_data.csv
│   ├── search_terms.json
│   └── products.xlsx
├── docs/
│   ├── BUG_REPORT_TEMPLATE.md
│   └── SAMPLE_BUG_REPORTS.md
├── .github/workflows/playwright.yml
├── Jenkinsfile
├── .env.example
├── pytest.ini
├── requirements.txt
├── Makefile
└── README.md
```

---

## Getting Started

### 1. Prerequisites
- Python **3.11+** and Git

### 2. Clone & create a virtual environment
```bash
git clone https://github.com/YOUR_USERNAME/daraz-ui-automation.git
cd daraz-ui-automation

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

### 3. Install dependencies & browsers
```bash
pip install -r requirements.txt
python -m playwright install --with-deps
```

### 4. Configure environment
```bash
cp .env.example .env             # Windows: copy .env.example .env
```
Edit `.env` for your details. **`.env` is git-ignored — never commit it.**

---

## Running Tests

```bash
pytest                      # full suite, headless
pytest --headed             # watch it in a real browser
pytest -m smoke             # smoke only
pytest -m regression        # regression suite
pytest -m validation        # validation checks
pytest -m data_driven       # CSV/JSON/Excel-driven
pytest tests/test_search.py # a single file
pytest -n 4                 # parallel (4 workers)
```

### Cross-browser
```bash
pytest --browser chromium                          # Chrome
pytest --browser firefox                           # Firefox
pytest --browser webkit                            # WebKit (Safari engine)
pytest --browser chromium --browser-channel msedge # Microsoft Edge
```

A `Makefile` wraps these: `make smoke`, `make firefox`, `make edge`, `make parallel`, etc.

---

## Reports

- **pytest-html:** `reports/report.html` (self-contained, open in any browser).
- **Allure:** `allure serve reports/allure-results` (requires the Allure CLI).
- **Failure evidence:** screenshots, videos, and traces auto-captured on failure.
  Open a trace with `playwright show-trace test-results/<...>/trace.zip`.

---

## Enabling the gated flows (optional)

Login / registration / checkout / profile are skipped by default. To attempt them locally:
```env
# in .env
DARAZ_EMAIL=your_email@example.com
DARAZ_PASSWORD=your_password
RUN_AUTH_TESTS=true
# RUN_CHECKOUT_TESTS=true   # checkout still stops before "Place Order"
```
```bash
RUN_AUTH_TESTS=true pytest -m auth --headed
```
Expect OTP/captcha prompts — this is Daraz's bot protection, not a script defect.

---

## CI/CD

- **GitHub Actions** (`.github/workflows/playwright.yml`) — runs smoke + regression +
  validation + data-driven tests across a **Chromium/Firefox matrix** on every push/PR and
  uploads the HTML report as an artifact.
- **Jenkins** (`Jenkinsfile`) — equivalent declarative pipeline: checkout → setup → install
  browsers → run tests → publish report.

---

## Author

**YOUR NAME** — QA Automation Engineer / SDET
[GitHub](https://github.com/YOUR_USERNAME) · [LinkedIn](https://linkedin.com/in/YOUR_PROFILE)

> Selectors target the live Daraz site and may need minor updates if its markup changes —
> expected for any real-world UI suite.
