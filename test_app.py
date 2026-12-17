import unittest

from app import greeting


class GreetingTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting("CI/CD"), "Hello, CI/CD!")


if __name__ == "__main__":
    unittest.main()
