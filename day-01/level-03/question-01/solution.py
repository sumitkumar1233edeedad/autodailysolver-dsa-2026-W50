from typing import List

def move_zeroes(nums: List[int]) -> None:
    '''Modify nums in-place to move all zeros to the end while preserving the order of non-zero elements.'''
    last_non_zero = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[last_non_zero], nums[i] = nums[i], nums[last_non_zero]
            last_non_zero += 1
