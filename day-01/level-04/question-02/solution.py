from typing import List

def longestOnes(nums: List[int], k: int) -> int:
    left = 0
    zero_count = 0
    max_len = 0
    for right, val in enumerate(nums):
        if val == 0:
            zero_count += 1
        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len
