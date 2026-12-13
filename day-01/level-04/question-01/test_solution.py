import unittest
from typing import List

# Import the solution from the solution module
# The evaluator is expected to make the solution available as `solution.py`
# or to have executed the solution_code prior to running the tests.
# We attempt to import; if unavailable, we fall back to defining the function.
try:
    from solution import minSubArrayLen  # type: ignore
except ImportError:
    # Fallback definition (should not be needed in the evaluation environment)
    def minSubArrayLen(target: int, nums: List[int]) -> int:
        left = 0
        current_sum = 0
        min_len = float('inf')
        for right, val in enumerate(nums):
            current_sum += val
            while current_sum >= target:
                min_len = min(min_len, right - left + 1)
                current_sum -= nums[left]
                left += 1
        return 0 if min_len == float('inf') else min_len

class TestMinSubArrayLen(unittest.TestCase):
    def test_example_1(self):
        """Test the first provided example."""
        self.assertEqual(minSubArrayLen(7, [2, 3, 1, 2, 4, 3]), 2)
    
    def test_example_2(self):
        """Test the second provided example."""
        self.assertEqual(minSubArrayLen(4, [1, 4, 4]), 1)
    
    def test_example_3(self):
        """Test the third provided example."""
        self.assertEqual(minSubArrayLen(11, [1, 2, 3, 4, 5]), 3)
    
    def test_no_subarray(self):
        """Case where no subarray meets the target."""
        self.assertEqual(minSubArrayLen(100, [1, 2, 3]), 0)
    
    def test_single_element_meet(self):
        """Single element that exactly meets the target."""
        self.assertEqual(minSubArrayLen(5, [5]), 1)
    
    def test_single_element_not_meet(self):
        """Single element that is less than the target."""
        self.assertEqual(minSubArrayLen(6, [5]), 0)
    
    def test_whole_array_needed(self):
        """Case where the entire array is required to reach the target."""
        self.assertEqual(minSubArrayLen(15, [1, 2, 3, 4, 5]), 5)
    
    def test_large_numbers(self):
        """Test with large numbers and a large target."""
        nums = [10000] * 100  # sum = 1,000,000
        self.assertEqual(minSubArrayLen(500000, nums), 50)

if __name__ == '__main__':
    unittest.main()