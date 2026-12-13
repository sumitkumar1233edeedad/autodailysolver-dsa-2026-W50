import unittest

class TestLongestOnes(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2), 6)
    def test_example2(self):
        self.assertEqual(longestOnes([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3), 10)
    def test_all_ones(self):
        self.assertEqual(longestOnes([1,1,1,1], 0), 4)
    def test_all_zeros_k_zero(self):
        self.assertEqual(longestOnes([0,0,0], 0), 0)
    def test_all_zeros_k_enough(self):
        self.assertEqual(longestOnes([0,0,0,0], 2), 2)
    def test_single_element_one(self):
        self.assertEqual(longestOnes([1], 0), 1)
    def test_single_element_zero_k_zero(self):
        self.assertEqual(longestOnes([0], 0), 0)
    def test_single_element_zero_k_one(self):
        self.assertEqual(longestOnes([0], 1), 1)
    def test_empty(self):
        self.assertEqual(longestOnes([], 0), 0)
