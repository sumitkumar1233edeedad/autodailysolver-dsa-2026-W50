from typing import List
import bisect

class Solution:
    """
    Solves the problem of selecting at most k non‑overlapping intervals
    with maximum total length.
    
    The algorithm:
    1. Sort intervals by their end coordinate.
    2. For each interval i compute p[i] – the index of the rightmost interval
       that ends before the start of i (binary search on the sorted ends).
    3. Dynamic programming over the number of chosen intervals.
       Let dp_j[i] be the maximum total length achievable using exactly j
       intervals among the first i+1 intervals (0‑based).
       The recurrence is:
           dp_j[i] = max(dp_j[i-1], length_i + dp_{j-1}[p[i]])
       where dp_{j-1}[p[i]] is 0 when p[i] == -1.
       We keep only the previous row (for j‑1) and compute the current row
       (for j) in a single left‑to‑right scan, giving O(n) space.
    4. The answer is the maximum dp_j[n‑1] for j = 0 … k.
       An early stop is added when a row does not improve over the previous
       row, because further rows cannot increase the total length (all
       lengths are positive).
    """
    def max_total_length(self, intervals: List[List[int]], k: int) -> int:
        if not intervals or k == 0:
            return 0

        # 1. Sort by end coordinate
        intervals.sort(key=lambda x: x[1])
        n = len(intervals)
        starts = [iv[0] for iv in intervals]
        ends   = [iv[1] for iv in intervals]
        lengths = [ends[i] - starts[i] + 1 for i in range(n)]

        # 2. Compute p[i] using binary search
        p = [-1] * n
        for i in range(n):
            # find rightmost index with end < starts[i]
            idx = bisect.bisect_left(ends, starts[i]) - 1
            p[i] = idx  # may be -1

        # 3. DP over number of intervals
        # dp for 0 intervals is all zeros
        prev = [0] * n   # dp for j-1 intervals
        best = 0         # answer for at most j intervals (j=0 gives 0)

        for j in range(1, k + 1):
            curr = [0] * n
            improved = False
            for i in range(n):
                take = lengths[i]
                if p[i] != -1:
                    take += prev[p[i]]
                # skip current interval
                skip = curr[i-1] if i > 0 else 0
                if take > skip:
                    curr[i] = take
                else:
                    curr[i] = skip
                if curr[i] != prev[i]:
                    improved = True
            # after processing all intervals, curr[-1] holds dp_j[n-1]
            if curr[-1] > best:
                best = curr[-1]
            # early stop: if this row did not improve over previous row,
            # further rows cannot improve (all lengths are positive)
            if not improved:
                break
            prev = curr  # move to next j

        return best


if __name__ == "__main__":
    # Simple manual test
    sol = Solution()
    print(sol.max_total_length([[1,3],[2,5],[4,6],[7,8]], 2))  # Expected 6
    print(sol.max_total_length([[1,4],[2,3],[3,5]], 1))        # Expected 4
    print(sol.max_total_length([[1,2],[2,3],[3,4]], 2))        # Expected 4
