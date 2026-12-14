import unittest

class TestReverseString(unittest.TestCase):
    def test_example1(self):
        s = ["h","e","l","l","o"]
        reverseString(s)
        self.assertEqual(s, ["o","l","l","e","h"])

    def test_example2(self):
        s = ["H","a","n","n","a","h"]
        reverseString(s)
        self.assertEqual(s, ["h","a","n","n","a","H"])

    def test_single_character(self):
        s = ["a"]
        reverseString(s)
        self.assertEqual(s, ["a"])

    def test_even_length(self):
        s = ["a","b","c","d"]
        reverseString(s)
        self.assertEqual(s, ["d","c","b","a"])

    def test_empty_list(self):
        s = []
        reverseString(s)
        self.assertEqual(s, [])

    def test_with_spaces_and_punctuation(self):
        s = [" ", "a", "b", "!", "c"]
        reverseString(s)
        self.assertEqual(s, ["c", "!", "b", "a", " "])

if __name__ == "__main__":
    unittest.main()