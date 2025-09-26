import unittest
from utils.date_time_utils import date_to_string, string_to_date
from datetime import datetime

class TestDateTimeUtils(unittest.TestCase):
    def test_date_to_string(self):
        date = datetime(2025, 9, 25, 20, 56, 0)
        self.assertEqual(date_to_string(date), "2025-09-25 20:56:00")

    def test_string_to_date(self):
        date_str = "2025-09-25 20:56:00"
        expected = datetime(2025, 9, 25, 20, 56, 0)
        self.assertEqual(string_to_date(date_str), expected)

    def test_date_to_string_none(self):
        with self.assertRaises(TypeError):
            date_to_string(None)

    def test_date_to_string_invalid_type(self):
        with self.assertRaises(TypeError):
            date_to_string("2025-09-25 20:56:00")

    def test_string_to_date_none(self):
        with self.assertRaises(ValueError):
            string_to_date(None)

    def test_string_to_date_empty_string(self):
        with self.assertRaises(ValueError):
            string_to_date("")
