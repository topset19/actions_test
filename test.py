import unittest


def initials(name):
    return "".join(word[0].upper() for word in name.split())


class InitialsTest(unittest.TestCase):
    def test_lowercase_full_name_with_extra_spaces(self):
        self.assertEqual(initials("  ada   lovelace  "), "AL")


if __name__ == "__main__":
    unittest.main()

