from typing import List

def find_max_length(nums: List[int]) -> int:
    '''Returns the maximum length of a contiguous subarray with equal number of 0s and 1s.'''
    prefix_sum = 0
    first_occurrence = {0: -1}
    max_len = 0
    for i, num in enumerate(nums):
        prefix_sum += 1 if num == 1 else -1
        if prefix_sum in first_occurrence:
            max_len = max(max_len, i - first_occurrence[prefix_sum])
        else:
            first_occurrence[prefix_sum] = i
    return max_len