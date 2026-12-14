from typing import List

def remove_overlapping_intervals(intervals: List[List[int]]) -> int:
    """
    Modifies `intervals` in-place so that the first k elements are
    non‑overlapping intervals (any order). Returns k, the number of intervals kept.
    
    The algorithm sorts intervals by their end point and then greedily selects
    intervals whose start is not less than the end of the last selected interval.
    This yields the maximum possible number of non‑overlapping intervals.
    """
    # Sort by end time (in‑place).
    intervals.sort(key=lambda x: x[1])
    
    write_idx = 0          # Position to write the next kept interval.
    last_end = -float('inf')  # End of the last kept interval.
    
    for start, end in intervals:
        # If the current interval does not overlap with the last kept one,
        # keep it (touching at endpoints is allowed).
        if start >= last_end:
            intervals[write_idx] = [start, end]
            write_idx += 1
            last_end = end
        # Otherwise, skip it (implicitly removed).
    
    return write_idx
