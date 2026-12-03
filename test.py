import unittest


from initials import initials


class InitialsTest(unittest.TestCase):
    def test_lowercase_full_name_with_extra_spaces(self):
        self.assertEqual(initials("  ada   lovelace  "), "AL")

    def test_single_word(self):
        self.assertEqual(initials("prince"), "P")

    def test_mixed_case_and_middle_names(self):
        self.assertEqual(initials("gRaCe bReWsTeR mUrRaY hOpPeR"), "GBMH")

    def test_whitespace_separators(self):
        for separator in ("\t", "\n", "\u00a0"):
            with self.subTest(separator=repr(separator)):
                self.assertEqual(initials("Ada" + separator + "Lovelace"), "AL")

    def test_empty_and_whitespace_only_names(self):
        for name in ("", "   ", "\t\n"):
            with self.subTest(name=name):
                self.assertEqual(initials(name), "")

    def test_accented_initials(self):
        self.assertEqual(initials("élodie åström"), "ÉÅ")

    def test_characters_without_letter_case(self):
        self.assertEqual(initials("李 小龙"), "李小")

    def test_punctuation_inside_words(self):
        self.assertEqual(initials("Anne-Marie O'Neill"), "AO")


if __name__ == "__main__":
    unittest.main()
