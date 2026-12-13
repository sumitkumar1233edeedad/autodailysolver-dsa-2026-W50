from typing import List

def sortColors(nums: List[int]) -> None:
    """
    Sorts an array consisting of 0s, 1s, and 2s in-place using the Dutch National Flag algorithm.
    The array is rearranged so that all 0s (red) come first, followed by 1s (white), then 2s (blue).
    
    Args:
        nums: List of integers where each integer is 0, 1, or 2.
    
    Returns:
        None. The input list is modified in-place.
    """
    low = 0               # Pointer for the next position of 0
    mid = 0               # Current element under consideration
    high = len(nums) - 1  # Pointer for the next position of 2
    
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:  # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
