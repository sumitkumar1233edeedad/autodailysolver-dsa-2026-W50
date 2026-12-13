# Set Matrix Zeroes

- **Day:** `Day 01`
- **Level:** `Level 07`
- **Question:** `Question 02`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given an `m x n` integer matrix `matrix`, if an element is `0`, set its entire row and column to `0`'s.

You must do it **in place**.

Constraints:
- 1 <= m, n <= 200
- -2^31 <= matrix[i][j] <= 2^31 - 1

Examples:

Example 1:
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]

Example 2:
Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]

---

## 💻 Starter Function

```python
from typing import List

def setZeroes(matrix: List[List[int]]) -> None:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previously, we practiced in-place matrix transformation with the Rotate Image problem, which required rotating layers of a square matrix. To build on that, the next logical step is another in-place 2D traversal that uses edge‑boundary optimization: setting rows and columns to zero when a zero is encountered. This problem reinforces scanning a matrix, using the first row and column as markers (a dual‑pointer‑like technique) to achieve O(1) extra space, while avoiding the duplication of rotation mechanics. It deepens understanding of in‑place constraints and boundary handling in 2D arrays.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
