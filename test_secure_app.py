import unittest
from secure_app import (
    validate_username,
    check_password_strength,
    safe_divide
)


class TestSecureApp(unittest.TestCase):

    def test_valid_username(self):
        self.assertTrue(validate_username("Aiyisha123"))

    def test_invalid_username(self):
        self.assertFalse(validate_username("ab"))

    def test_weak_password(self):
        self.assertEqual(
            check_password_strength("abc"),
            "Weak"
        )

    def test_strong_password(self):
        self.assertEqual(
            check_password_strength("Example123"),
            "Strong"
        )

    def test_safe_divide(self):
        self.assertEqual(safe_divide(10, 2), 5)

    def test_divide_by_zero(self):
        self.assertIn("Error", safe_divide(10, 0))


if __name__ == "__main__":
    unittest.main()
