.PHONY: install browsers test smoke regression validation data-driven headed parallel \
        chrome firefox edge allure report clean

install:          ## Install Python dependencies
	pip install -r requirements.txt

browsers:         ## Install Playwright browser binaries
	python -m playwright install --with-deps

test:             ## Run the full suite (headless)
	pytest

smoke:            ## Run smoke tests
	pytest -m smoke

regression:       ## Run regression tests
	pytest -m regression

validation:       ## Run validation tests
	pytest -m validation

data-driven:      ## Run data-driven (CSV/JSON/Excel) tests
	pytest -m data_driven

headed:           ## Run with a visible browser
	pytest --headed

parallel:         ## Run across 4 workers
	pytest -n 4

chrome:           ## Run on Chrome (Chromium)
	pytest --browser chromium

firefox:          ## Run on Firefox
	pytest --browser firefox

edge:             ## Run on Microsoft Edge (Chromium channel)
	pytest --browser chromium --browser-channel msedge

allure:           ## Generate + open the Allure report (needs allure CLI)
	allure serve reports/allure-results

report:           ## Open the pytest-html report
	xdg-open reports/report.html || open reports/report.html

clean:            ## Remove generated artifacts
	rm -rf reports test-results .pytest_cache __pycache__ */__pycache__
