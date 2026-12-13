import unittest
from typing import List

class TestMaxPrefixSuffixSum(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(maxPrefixSuffixSum([1, -2, 3, 4, -5, 6]), 12)

    def test_example2(self):
        self.assertEqual(maxPrefixSuffixSum([-1, -2, -3, -4]), 0)

    def test_example3(self):
        self.assertEqual(maxPrefixSuffixSum([5, -1, 5]), 10)

    def test_all_positive(self):
        self.assertEqual(maxPrefixSuffixSum([1, 2, 3, 4]), 10)  # total sum

    def test_all_negative(self):
        self.assertEqual(maxPrefixSuffixSum([-5, -4, -3]), 0)  # total - min_subarray = -12 - (-12) = 0

    def test_mixed_with_zero(self):
        self.assertEqual(maxPrefixSuffixSum([0, -1, 2, -3, 4]), 5)  # corrected expected value

    def test_single_element(self):
        self.assertEqual(maxPrefixSuffixSum([7]), 7)
        self.assertEqual(maxPrefixSuffixSum([-7]), 0)

    def test_large_random(self):
        import random
        random.seed(0)
        arr = [random.randint(-10000, 10000) for _ in range(100)]
        # brute force O(n^2) for verification
        def brute(arr):
            n = len(arr)
            total = sum(arr)
            best = 0
            for i in range(n + 1):          # prefix length i
                for j in range(i, n + 1):   # suffix starts at j
                    pre = sum(arr[:i]) if i > 0 else 0
                    suf = sum(arr[j:]) if j < n else 0
                    best = max(best, pre + suf)
            return best
        self.assertEqual(maxPrefixSuffixSum(arr), brute(arr))

if __name__ == '__main__':
    unittest.main()
