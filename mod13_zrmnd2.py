"""
Name: Zach Molnar
File: mod13_pawprint.py
Description: Unit tests for Project 3 stock visualizer input validation.
"""

import re
import unittest
from datetime import datetime


def validate_symbol(symbol):
    """
    Symbol must be capitalized and contain 1-7 alphabetic characters.
    Examples of valid symbols: A, AAPL, GOOGL
    """
    return bool(re.fullmatch(r"[A-Z]{1,7}", symbol))


def validate_chart_type(chart_type):
    """
    Chart type must be 1 numeric character and either 1 or 2.
    """
    return bool(re.fullmatch(r"[1-2]", chart_type))


def validate_time_series(time_series):
    """
    Time series must be 1 numeric character from 1 through 4.
    """
    return bool(re.fullmatch(r"[1-4]", time_series))


def validate_date(date_text):
    """
    Date must be in YYYY-MM-DD format and must be a real date.
    """
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


class TestStockVisualizerInputs(unittest.TestCase):

    def test_valid_symbols(self):
        self.assertTrue(validate_symbol("A"))
        self.assertTrue(validate_symbol("AAPL"))
        self.assertTrue(validate_symbol("GOOGL"))

    def test_invalid_symbols(self):
        self.assertFalse(validate_symbol("aapl"))
        self.assertFalse(validate_symbol("AAP123"))
        self.assertFalse(validate_symbol("ABCDEFGH"))
        self.assertFalse(validate_symbol(""))
        self.assertFalse(validate_symbol("AA PL"))

    def test_valid_chart_types(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_invalid_chart_types(self):
        self.assertFalse(validate_chart_type("0"))
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("12"))
        self.assertFalse(validate_chart_type("A"))
        self.assertFalse(validate_chart_type(""))

    def test_valid_time_series(self):
        self.assertTrue(validate_time_series("1"))
        self.assertTrue(validate_time_series("2"))
        self.assertTrue(validate_time_series("3"))
        self.assertTrue(validate_time_series("4"))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("12"))
        self.assertFalse(validate_time_series("A"))
        self.assertFalse(validate_time_series(""))

    def test_valid_start_dates(self):
        self.assertTrue(validate_date("2024-01-01"))
        self.assertTrue(validate_date("2025-12-31"))

    def test_invalid_start_dates(self):
        self.assertFalse(validate_date("01-01-2024"))
        self.assertFalse(validate_date("2024/01/01"))
        self.assertFalse(validate_date("2024-13-01"))
        self.assertFalse(validate_date("2024-02-30"))
        self.assertFalse(validate_date(""))

    def test_valid_end_dates(self):
        self.assertTrue(validate_date("2024-06-15"))
        self.assertTrue(validate_date("2026-04-24"))

    def test_invalid_end_dates(self):
        self.assertFalse(validate_date("06-15-2024"))
        self.assertFalse(validate_date("2024/06/15"))
        self.assertFalse(validate_date("2024-00-10"))
        self.assertFalse(validate_date("2024-04-31"))
        self.assertFalse(validate_date(""))


if __name__ == "__main__":
    unittest.main()
