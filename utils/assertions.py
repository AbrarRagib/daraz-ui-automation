"""A lightweight soft-assertion collector.

Lets a single test validate multiple things and report *all* failures at once
(useful for validation-heavy checks like a product page or order summary),
rather than stopping at the first failed assertion.
"""
from __future__ import annotations

from utils.logger import log


class SoftAssert:
    def __init__(self) -> None:
        self._failures: list[str] = []

    def check(self, condition: bool, message: str) -> None:
        if condition:
            log.info("PASS: %s", message)
        else:
            log.warning("FAIL: %s", message)
            self._failures.append(message)

    def check_equal(self, actual, expected, message: str) -> None:
        self.check(actual == expected, f"{message} (expected={expected!r}, actual={actual!r})")

    def assert_all(self) -> None:
        """Raise a single AssertionError summarising every collected failure."""
        if self._failures:
            summary = "\n  - ".join(self._failures)
            raise AssertionError(f"{len(self._failures)} soft assertion(s) failed:\n  - {summary}")
