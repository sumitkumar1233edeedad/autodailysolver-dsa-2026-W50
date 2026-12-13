from typing import List

def linear_search(nums: List[int], target: int) -> int:
    '''Perform linear search for target in nums.
    Returns the index of the first occurrence of target, or -1 if not found.'''
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1