import unittest

from initials import initials


class InitialsDemoTest(unittest.TestCase):
    def test_two_word_name(self):
        self.assertEqual(initials("Ada Lovelace"), "AL")

    def test_intentional_failure(self):
        # The function returns "GH". Expect "GX" to demonstrate a failure.
        self.assertEqual(initials("Grace Hopper"), "GX")


if __name__ == "__main__":
    unittest.main(verbosity=2)
