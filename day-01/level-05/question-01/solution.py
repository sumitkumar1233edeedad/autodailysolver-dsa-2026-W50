from typing import List

def product_except_self(nums: List[int]) -> List[int]:
    '''
    Return an array where each element at index i is the product of all
    elements of nums except nums[i].

    The algorithm runs in O(n) time and uses O(1) extra space (excluding
    the output array).
    '''
    n = len(nums)
    answer = [1] * n

    # Prefix product
    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    # Suffix product
    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer