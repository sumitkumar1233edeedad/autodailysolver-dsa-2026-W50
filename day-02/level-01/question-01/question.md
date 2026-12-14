# Reverse String

- **Day:** `Day 02`
- **Level:** `Level 01`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Two Pointers`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem**
Given a string `s` represented as an array of characters `s`, reverse the array in-place using O(1) extra memory.

**Constraints**
- 1 <= s.length <= 10^5
- s[i] is a printable ASCII character.

**Examples**

Example 1:
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

Example 2:
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]

**Note**
You must modify the input array directly with O(1) extra space.

---

## 💻 Starter Function

```python
def reverseString(s: List[str]) -> None:
    """
    Do not return anything, modify s in-place instead.
    """
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous questions focused on interval manipulation, matrix transformations, and sorting colors—problems that used two pointers but in more complex contexts (e.g., merging intervals, zero‑setting, partitioning). To solidify the foundational two‑end traversal pattern, the next logical step is a classic, straightforward problem: reversing an array/string by swapping elements from the two ends toward the center. This reinforces the core mechanics of left/right pointers meeting at the middle, performing in‑place swaps, and using O(1) extra space, without overlapping any previously solved titles or mechanics.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
