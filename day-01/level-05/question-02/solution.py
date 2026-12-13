from typing import List

def maxPrefixSuffixSum(nums: List[int]) -> int:
    """
    Return the maximum sum of a non‑overlapping prefix and suffix.
    The answer equals total_sum - min(0, min_subarray_sum),
    where min_subarray_sum is the minimum sum over all non‑empty
    contiguous subarrays (Kadane’s algorithm for minimum).
    """
    if not nums:
        return 0

    total = sum(nums)
    # Kadane for minimum subarray sum (non‑empty)
    cur_min = best_min = nums[0]
    for x in nums[1:]:
        cur_min = min(x, cur_min + x)
        best_min = min(best_min, cur_min)

    # we may also choose an empty middle part (sum 0)
    middle_min = min(0, best_min)
    return total - middle_min
