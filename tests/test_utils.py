import unittest
from src.scraper.utils import clean_text, normalize_price, deduplicate

class TestUtils(unittest.TestCase):
    def test_clean_text(self):
        self.assertEqual(clean_text("  hello   world  "), "hello world")
        self.assertEqual(clean_text(""), "")
        self.assertEqual(clean_text(None), "")

    def test_normalize_price(self):
        self.assertEqual(normalize_price("$1,234.56"), 1234.56)
        self.assertEqual(normalize_price("Price: 99.99 USD"), 99.99)
        self.assertEqual(normalize_price("No price"), 0.0)

    def test_deduplicate(self):
        products = [
            {'title': 'A', 'price': 10},
            {'title': 'B', 'price': 20},
            {'title': 'A', 'price': 10},
        ]
        unique = deduplicate(products)
        self.assertEqual(len(unique), 2)

if __name__ == '__main__':
    unittest.main()