"""Unit tests for the JSON response validator. Run: python -m unittest."""
import unittest
from validator import validate_response, ValidationError

class ValidatorTests(unittest.TestCase):
    def test_valid_response(self):
        data = {"category":"academic","priority":"low","response":"Routed.","confidence":0.8}
        self.assertEqual(validate_response(data)["category"], "academic")

    def test_empty(self):
        with self.assertRaises(ValidationError):
            validate_response("")

    def test_malformed_json(self):
        with self.assertRaises(ValidationError):
            validate_response("{bad json")

    def test_invalid_category(self):
        with self.assertRaises(ValidationError):
            validate_response({"category":"finance","priority":"low","response":"Routed.","confidence":0.8})

    def test_empty_response_text(self):
        with self.assertRaises(ValidationError):
            validate_response({"category":"academic","priority":"low","response":" ","confidence":0.8})

if __name__ == "__main__":
    unittest.main()
