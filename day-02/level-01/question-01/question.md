# Reverse String

- **Day:** `Day 02`
- **Level:** `Level 01`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Two Pointers`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given a string `s` represented as an array of characters, reverse the array in-place using O(1) extra memory.\n\n**Constraints**\n- 1 <= s.length <= 10^5\n- s contains printable ASCII characters.\n\n**Examples**\n\nExample 1:\nInput: s = [\"h\",\"e\",\"l\",\"l\",\"o\"]\nOutput: [\"o\",\"l\",\"l\",\"e\",\"h\"]\n\nExample 2:\nInput: s = [\"H\",\"a\",\"n\",\"n\",\"a\",\"h\"]\nOutput: [\"h\",\"a\",\"n\",\"n\",\"a\",\"H\"]

---

## 💻 Starter Function

```python
def reverseString(s: List[str]) -> None:\n    \"\"\"\n    Do not return anything, modify s in-place instead.\n    \"\"\"
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous days focused on array transformation problems like sorting colors, rotating images, zeroing matrices, and interval manipulations—each required more complex state tracking or multiple passes. Today's slot introduces the foundational Two Pointers pattern: two‑end traversal where left and right pointers move toward each other to perform an in‑place operation. Reversing a string is the canonical easy problem that embodies this core mechanic: left starts at 0, right at n‑1, swap elements, and move inward until they meet. It reinforces pointer manipulation, O(1) space, and linear time without overlapping with any previously solved titles or slugs, providing a clean stepping stone toward harder two‑pointer challenges.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
