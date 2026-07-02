"""Data-driven test helpers: read test data from CSV, JSON, and Excel.

These functions return plain Python lists/dicts that plug straight into
``pytest.mark.parametrize`` — the Playwright/Python equivalent of a
TestNG ``@DataProvider``.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

from config.config import DATA_DIR
from utils.logger import log


def read_csv(filename: str) -> list[dict[str, str]]:
    """Return each CSV row as a dict keyed by header."""
    path = _resolve(filename)
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    log.info("Loaded %d rows from CSV '%s'", len(rows), filename)
    return rows


def read_json(filename: str) -> Any:
    """Return the parsed JSON content of a data file."""
    path = _resolve(filename)
    with path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    log.info("Loaded JSON '%s'", filename)
    return data


def read_excel(filename: str, sheet: str | None = None) -> list[dict[str, Any]]:
    """Return rows from an .xlsx sheet as dicts keyed by the header row."""
    path = _resolve(filename)
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb[sheet] if sheet else wb.active

    rows_iter = ws.iter_rows(values_only=True)
    headers = [str(h) for h in next(rows_iter)]
    records = [
        dict(zip(headers, row))
        for row in rows_iter
        if any(cell is not None for cell in row)
    ]
    wb.close()
    log.info("Loaded %d rows from Excel '%s'", len(records), filename)
    return records


def _resolve(filename: str) -> Path:
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Test data file not found: {path}")
    return path
