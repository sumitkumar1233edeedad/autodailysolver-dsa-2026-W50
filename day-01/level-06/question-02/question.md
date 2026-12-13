# Sort Colors

- **Day:** `Day 01`
- **Level:** `Level 06`
- **Question:** `Question 02`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given an array `nums` with `n` objects colored red, white, or blue, sort them **in‑place** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers `0`, `1`, and `2` to represent the color red, white, and blue respectively.

**Constraints**
- `1 <= nums.length <= 300`
- `nums[i]` is `0`, `1`, or `2`

**Examples**

**Example 1**
Input: `nums = [2,0,2,1,1,0]`
Output: `[0,0,1,1,2,2]`

**Example 2**
Input: `nums = [2,0,1]`
Output: `[0,1,2]`

**Example 3**
Input: `nums = [0]`
Output: `[0]`

**Note**: You must solve this problem without using the library's sort function.

---

## 💻 Starter Function

```python
def sortColors(nums: List[int]) -> None:
    """
    Do not return anything, modify nums in-place instead.
    """
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous question (Kth Largest Element in an Array) practiced partitioning via quickselect to find a specific order statistic, emphasizing a selection‑based use of partitioning. To build on that, we now shift to a complementary twist: fully ordering an array with only three distinct values using an in‑place, dual‑pointer (low/mid/high) approach. This reinforces the core partitioning concept while requiring edge‑boundary optimization and simultaneous handling of three groups, diverging from the selection mechanic and avoiding duplication of heap, binary search, or sliding‑window techniques used earlier. The problem thus deepens understanding of partitioning strategies in a new context.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
