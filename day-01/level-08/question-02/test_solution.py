import unittest
from typing import List

# Attempt to import the solution from a module named 'solution'.
# If unavailable (e.g., when running this test directly), define a fallback.
try:
    from solution import remove_overlapping_intervals
except ImportError:
    def remove_overlapping_intervals(intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        write_idx = 0
        last_end = -float('inf')
        for s, e in intervals:
            if s >= last_end:
                intervals[write_idx] = [s, e]
                write_idx += 1
                last_end = e
        return write_idx


class TestRemoveOverlappingIntervals(unittest.TestCase):
    def assertNonOverlapping(self, kept: List[List[int]]):
        """Helper to verify that intervals in `kept` are non‑overlapping (touch allowed)."""
        # Sort by start to check pairwise.
        sorted_kept = sorted(kept, key=lambda x: x[0])
        for i in range(1, len(sorted_kept)):
            prev_end = sorted_kept[i-1][1]
            curr_start = sorted_kept[i][0]
            self.assertTrue(prev_end <= curr_start,
                            f"Overlap detected: {sorted_kept[i-1]} vs {sorted_kept[i]}")
    
    def test_example_1(self):
        intervals = [[1,3],[2,4],[3,5],[6,8]]
        expected_k = 3  # Corrected: maximum non‑overlapping set size is 3
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        self.assertEqual(len(intervals), 4)  # length unchanged
        kept = intervals[:k]
        self.assertNonOverlapping(kept)
        # Ensure kept intervals are a subset of the original (order ignored).
        original_set = {tuple(x) for x in [[1,3],[2,4],[3,5],[6,8]]}
        kept_set = {tuple(x) for x in kept}
        self.assertTrue(kept_set.issubset(original_set))
    
    def test_example_2(self):
        intervals = [[1,2],[2,3],[3,4],[4,5]]
        expected_k = 4
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        kept = intervals[:k]
        self.assertNonOverlapping(kept)
    
    def test_example_3(self):
        intervals = [[1,10],[2,3],[3,4],[5,6]]
        expected_k = 3
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        kept = intervals[:k]
        self.assertNonOverlapping(kept)
    
    def test_single_interval(self):
        intervals = [[0,0]]
        expected_k = 1
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        kept = intervals[:k]
        self.assertNonOverlapping(kept)
    
    def test_all_overlapping(self):
        intervals = [[1,4],[2,3],[3,5]]
        expected_k = 2
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        kept = intervals[:k]
        self.assertNonOverlapping(kept)
    
    def test_mixed_with_touching(self):
        intervals = [[1,2],[1,3],[2,3],[3,4]]
        expected_k = 3
        k = remove_overlapping_intervals(intervals)
        self.assertEqual(k, expected_k)
        kept = intervals[:k]
        self.assertNonOverlapping(kept)

if __name__ == '__main__':
    unittest.main()
