import unittest

class TestFindMaxLength(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(find_max_length([0, 1]), 2)

    def test_example2(self):
        self.assertEqual(find_max_length([0, 1, 0]), 2)

    def test_example3(self):
        self.assertEqual(find_max_length([0, 0, 1]), 2)

    def test_all_zeros(self):
        self.assertEqual(find_max_length([0, 0, 0, 0]), 0)

    def test_all_ones(self):
        self.assertEqual(find_max_length([1, 1, 1, 1]), 0)

    def test_alternating(self):
        self.assertEqual(find_max_length([0, 1, 0, 1, 0, 1]), 6)

    def test_empty(self):
        self.assertEqual(find_max_length([]), 0)

    def test_single_element(self):
        self.assertEqual(find_max_length([0]), 0)
        self.assertEqual(find_max_length([1]), 0)

    def test_complex(self):
        self.assertEqual(find_max_length([0,0,1,0,0,1,1]), 6)