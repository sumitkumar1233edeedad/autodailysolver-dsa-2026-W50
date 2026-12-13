from typing import List

def removeDuplicates(nums: List[int]) -> int:
    """
    Remove duplicates from a sorted integer array in-place.
    
    Args:
        nums: List[int] - sorted list of integers (may be empty).
    
    Returns:
        int: The number of unique elements after removing duplicates.
             The first k elements of nums contain the unique values.
    """
    if not nums:
        return 0
    
    # i points to the last unique element's index
    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
    return i + 1
