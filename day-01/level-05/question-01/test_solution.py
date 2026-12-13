import unittest
from typing import List

def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    answer = [1] * n
    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]
    return answer

class TestProductExceptSelf(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])

    def test_example2(self):
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_two_elements(self):
        self.assertEqual(product_except_self([2, 3]), [3, 2])
        self.assertEqual(product_except_self([-2, 5]), [5, -2])

    def test_all_zeros_except_one(self):
        self.assertEqual(product_except_self([0, 0, 0, 5]), [0, 0, 0, 0])
        self.assertEqual(product_except_self([0, 4, 0]), [0, 0, 0])

    def test_no_zeros(self):
        self.assertEqual(product_except_self([1, -1, 2, -2]), [4, -4, 2, -2])

    def test_multiple_zeros(self):
        self.assertEqual(product_except_self([0, 0, 1, 2]), [0, 0, 0, 0])

    def test_negative_numbers(self):
        self.assertEqual(product_except_self([-1, -2, -3, -4]), [-24, -12, -8, -6])

if __name__ == '__main__':
    unittest.main()