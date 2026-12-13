from typing import List

def minSubArrayLen(target: int, nums: List[int]) -> int:
    """
    Returns the minimal length of a contiguous subarray of `nums`
    whose sum is greater than or equal to `target`. If no such subarray
    exists, returns 0.
    """
    left = 0
    current_sum = 0
    min_len = float('inf')
    
    for right, val in enumerate(nums):
        current_sum += val
        # Shrink the window from the left as long as the sum meets the target
        while current_sum >= target:
            window_len = right - left + 1
            if window_len < min_len:
                min_len = window_len
            current_sum -= nums[left]
            left += 1
    
    return 0 if min_len == float('inf') else min_len