# Maximum Sum of Non-Overlapping Prefix and Suffix

- **Day:** `Day 01`
- **Level:** `Level 05`
- **Question:** `Question 02`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given an integer array `nums`, you may select a prefix (possibly empty) and a suffix (possibly empty) such that they do not overlap – the last index of the chosen prefix must be strictly less than the first index of the chosen suffix. Return the maximum possible sum of the elements in the selected prefix and suffix. If both are empty, the sum is 0.

**Constraints**
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

**Examples**

Example 1:
Input: nums = [1, -2, 3, 4, -5, 6]
Output: 12
Explanation: The total sum is 7. The minimum subarray sum is -5 (the subarray [-5]). Answer = total - min_subarray_sum = 7 - (-5) = 12. This corresponds to taking prefix [1, -2, 3, 4] (sum = 6) and suffix [6] (sum = 6).

Example 2:
Input: nums = [-1, -2, -3, -4]
Output: 0
Explanation: Total sum = -10, minimum subarray sum = -10 (the whole array). Answer = -10 - (-10) = 0, achieved by taking both prefix and suffix empty.

Example 3:
Input: nums = [5, -1, 5]
Output: 10
Explanation: Total sum = 9, minimum subarray sum = -1. Answer = 9 - (-1) = 10, obtained by prefix [5] and suffix [5].

**Note**: An O(n) time and O(1) extra space solution exists by computing the total sum and the minimum subarray sum (a Kadane‑style variation) or by building prefix‑max and suffix‑max arrays and scanning for the best split point.

---

## 💻 Starter Function

```python
def maxPrefixSuffixSum(nums: List[int]) -> int:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous question (Product of Array Except Self) practiced building prefix and suffix products to compute an output array without division, emphasizing the core pattern of prefix‑suffix transforms. This new problem continues to reinforce that pattern but shifts the operation from product to sum and changes the goal: instead of producing an array of combined prefix‑suffix values for each index, we seek the maximum sum of a non‑overlapping prefix and suffix. This requires a complementary twist – we can solve it by finding the minimum subarray sum (a Kadane variant) or by computing prefix‑max and suffix‑max arrays and scanning for the optimal split, which encourages in‑place or O(1) space optimizations and careful handling of edge boundaries. The problem avoids duplication because it deals with sums rather than products, has a different objective (maximizing a combined prefix‑suffix sum under a non‑overlap constraint), and uses a distinct algorithmic insight (minimum subarray sum) while still practicing the essential prefix‑suffix transformation technique.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
