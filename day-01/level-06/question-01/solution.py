from typing import List
import heapq

def findKthLargest(nums: List[int], k: int) -> int:
    '''Return the kth largest element in the array using a min-heap of size k.'''
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]
