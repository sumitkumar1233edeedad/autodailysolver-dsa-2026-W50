# Move Zeroes

- **Day:** `Day 01`
- **Level:** `Level 03`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement\n\nGiven an integer array `nums`, move all `0`'s to the end of the array while maintaining the relative order of the non-zero elements.\n\nYou must do this **in-place** without making a copy of the array.\n\nConstraints:\n- 1 <= nums.length <= 10^4\n- -2^31 <= nums[i] <= 2^31 - 1\n\n**Examples\n\nExample 1:\n```\nInput: nums = [0,1,0,3,12]\nOutput: [1,3,12,0,0]\nExplanation: After moving zeros to the end, the non-zero elements retain their original order.\n```\n\nExample 2:\n```\nInput: nums = [0]\nOutput: [0]\n```

---

## 💻 Starter Function

```python
from typing import List\n\ndef move_zeroes(nums: List[int]) -> None:\n    \"\"\"\n    Modify nums in-place to move all zeros to the end while preserving the order of non-zero elements.\n    \"\"\"
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previously solved problems focused on linear search and duplicate detection, which primarily involved scanning arrays and using hash sets or simple comparisons. The next logical step is to practice in-place array transformation using the two‑pointer technique. 'Move Zeroes' requires a fast pointer to scan the array and a slow pointer to track the position where the next non‑zero element should be placed. This reinforces the core mechanics of fast/slow pointers and in‑place modification without relying on extra space, directly building on the linear traversal theme while introducing a new mutation pattern distinct from duplicate removal or search.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
