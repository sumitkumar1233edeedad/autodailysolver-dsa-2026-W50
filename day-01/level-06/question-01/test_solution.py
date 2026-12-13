import unittest
from typing import List

def findKthLargest(nums: List[int], k: int) -> int:
    import heapq
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]

class TestFindKthLargest(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(findKthLargest([3,2,1,5,6,4], 2), 5)

    def test_example2(self):
        self.assertEqual(findKthLargest([3,2,3,1,2,4,5,5,6], 4), 4)

    def test_single_element(self):
        self.assertEqual(findKthLargest([1], 1), 1)

    def test_all_same(self):
        self.assertEqual(findKthLargest([7,7,7,7], 2), 7)

    def test_negative_numbers(self):
        self.assertEqual(findKthLargest([-1,-3,-2,-4,-5], 3), -3)

    def test_k_equals_length(self):
        self.assertEqual(findKthLargest([5,1,3,4,2], 5), 1)

    def test_random(self):
        import random
        arr = [random.randint(-10000,10000) for _ in range(1000)]
        k = random.randint(1, len(arr))
        expected = sorted(arr, reverse=True)[k-1]
        self.assertEqual(findKthLargest(arr, k), expected)

if __name__ == '__main__':
    unittest.main()
