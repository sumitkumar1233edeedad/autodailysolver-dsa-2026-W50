from typing import List

def find_duplicates(nums: List[int]) -> List[int]:
    '''Find all duplicates in an array where each element is in the range [1, n]
    and each integer appears at most twice.

    The algorithm uses the input array itself as a hash map by marking visited
    indices as negative. When we encounter a value whose corresponding index
    is already negative, we have found a duplicate.

    Args:
        nums: List of integers.

    Returns:
        A list of integers that appear twice in the input array.
    '''
    duplicates = []
    for num in nums:
        idx = abs(num) - 1          # map value to index (0‑based)
        if nums[idx] < 0:           # already seen -> duplicate
            duplicates.append(abs(num))
        else:
            nums[idx] = -nums[idx]  # mark as visited
    return duplicates