import unittest
from typing import List

class Solution:
    def max_total_length(self, intervals: List[List[int]], k: int) -> int:
        if not intervals or k == 0:
            return 0
        intervals.sort(key=lambda x: x[1])
        n = len(intervals)
        starts = [iv[0] for iv in intervals]
        ends   = [iv[1] for iv in intervals]
        lengths = [ends[i] - starts[i] + 1 for i in range(n)]
        import bisect
        p = [-1] * n
        for i in range(n):
            idx = bisect.bisect_left(ends, starts[i]) - 1
            p[i] = idx
        prev = [0] * n
        best = 0
        for j in range(1, k + 1):
            curr = [0] * n
            for i in range(n):
                take = lengths[i]
                if p[i] != -1:
                    take += prev[p[i]]
                skip = curr[i-1] if i > 0 else 0
                curr[i] = take if take > skip else skip
            if curr[-1] > best:
                best = curr[-1]
            prev = curr
        return best


class TestMaxTotalLength(unittest.TestCase):
    def setUp(self):
        self.sol = Solution()

    def test_example_1(self):
        intervals = [[1,3],[2,5],[4,6],[7,8]]
        k = 2
        self.assertEqual(self.sol.max_total_length(intervals, k), 6)

    def test_example_2(self):
        intervals = [[1,4],[2,3],[3,5]]
        k = 1
        self.assertEqual(self.sol.max_total_length(intervals, k), 4)

    def test_example_3(self):
        intervals = [[1,2],[2,3],[3,4]]
        k = 2
        self.assertEqual(self.sol.max_total_length(intervals, k), 4)

    def test_single_interval(self):
        intervals = [[5,10]]
        self.assertEqual(self.sol.max_total_length(intervals, 1), 6)
        self.assertEqual(self.sol.max_total_length(intervals, 0), 0)

    def test_all_non_overlapping(self):
        intervals = [[1,2],[3,4],[5,6]]
        self.assertEqual(self.sol.max_total_length(intervals, 3), 6)
        self.assertEqual(self.sol.max_total_length(intervals, 2), 4)
        self.assertEqual(self.sol.max_total_length(intervals, 1), 2)

    def test_overlapping_chain(self):
        intervals = [[1,5],[2,3],[4,6],[7,8]]
        # best with k=2: [1,5] length5 + [7,8] length2 =7
        self.assertEqual(self.sol.max_total_length(intervals, 2), 7)
        # k=1: max length single interval is [1,5] length5
        self.assertEqual(self.sol.max_total_length(intervals, 1), 5)

    def test_empty(self):
        self.assertEqual(self.sol.max_total_length([], 5), 0)

if __name__ == "__main__":
    unittest.main()
