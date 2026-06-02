

import unittest

import unittest

# Function that takes a string and splits it into a list of words
def break_words(stuff):
    """
    This function breaks a sentence into individual words
    using space (" ") as the separator.
    """
    words = stuff.split(" ")  # Split string into list based on spaces
    return words


class TestBreakWords(unittest.TestCase):

    # Test 1: Normal sentence
    def test_normal_sentence(self):
        self.assertEqual(
            break_words("All good things"),
            ["All", "good", "things"]
        )

    # Test 2: Single word
    def test_single_word(self):
        self.assertEqual(
            break_words("Hello"),
            ["Hello"]
        )

    # Test 3: Empty string
    def test_empty_string(self):
        self.assertEqual(
            break_words(""),
            [""]
        )

    # Test 4: Multiple spaces between words
    def test_multiple_spaces(self):
        self.assertEqual(
            break_words("All  good   things"),
            ["All", "", "good", "", "", "things"]
        )

    # Test 5: Sentence with numbers and symbols
    def test_numbers_and_symbols(self):
        self.assertEqual(
            break_words("I have 2 apples! and 3 bananas."),
            ["I", "have", "2", "apples!", "and", "3", "bananas."]
        )


if __name__ == "__main__":
    unittest.main()
class TestBreakWords(unittest.TestCase):

    # Test 1: Normal sentence
    def test_normal_sentence(self):
        self.assertEqual(
            break_words("All good things"),
            ["All", "good", "things"]
        )

    # Test 2: Single word
    def test_single_word(self):
        self.assertEqual(
            break_words("Hello"),
            ["Hello"]
        )

    # Test 3: Empty string
    def test_empty_string(self):
        self.assertEqual(
            break_words(""),
            [""]
        )

    # Test 4: Multiple spaces between words
    def test_multiple_spaces(self):
        self.assertEqual(
            break_words("All  good   things"),
            ["All", "", "good", "", "", "things"]
        )

    # Test 5: Sentence with numbers and symbols
    def test_numbers_and_symbols(self):
        self.assertEqual(
            break_words("I have 2 apples! and 3 bananas."),
            ["I", "have", "2", "apples!", "and", "3", "bananas."]
        )


if __name__ == "__main__":
    unittest.main()