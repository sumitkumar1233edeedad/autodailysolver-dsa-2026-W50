# Rotate Image

- **Day:** `Day 01`
- **Level:** `Level 07`
- **Question:** `Question 01`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement**
Given an `n x n` 2D matrix representing an image, rotate the image by 90 degrees (clockwise) **in-place**.

**Constraints**
- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`

**Examples**

Example 1:
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]

Example 2:
Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

**Note**
You must modify the input 2D matrix directly. Do not return another matrix.

---

## 💻 Starter Function

```python
from typing import List

def rotate(matrix: List[List[int]]) -> None:
    """Rotate the given n x n matrix 90 degrees clockwise in-place."""
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous five problems focused on one‑dimensional array manipulations such as sliding windows, prefix/suffix products, ordering, and selection. This establishes a solid foundation in linear traversal and direct indexing. The logical next step is to extend these ideas to two‑dimensional structures, beginning with a canonical matrix transformation: rotating an n×n matrix 90 degrees clockwise. This problem reinforces in‑place modification, layer‑by‑layer processing, and index mapping—core mechanics of 2D matrix traversal—while avoiding any overlap with the earlier 1D array topics. It prepares learners for more complex traversals like spiral or diagonal processing in subsequent levels.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
