from typing import List


def reverseString(s: List[str]) -> None:
    """
    Reverses the list of characters in-place using O(1) extra memory.
    Uses two-pointer technique: one pointer starts at the beginning,
    the other at the end, and they swap elements while moving towards each other.
    """
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
