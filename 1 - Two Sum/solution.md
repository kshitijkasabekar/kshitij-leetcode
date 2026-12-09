# 1. Two Sum

## Problem

Given an array of integers `nums` and an integer `target`, return the **indices** of the two numbers that add up to `target`.

- Each input has **exactly one** solution.
- The same element may not be used twice.
- The answer can be returned in any order.

**Example:**

```
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Explanation: nums[0] + nums[1] = 2 + 7 = 9
```

## Approach: Brute Force (Check Every Pair)

The simplest way to find two numbers that sum to `target` is to try **every possible pair** of indices `(i, j)` where `i < j`, and return the first pair whose values add up to `target`.

### Code

```python
from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums) - 1):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return i , j
```

### How It Works

1. **Outer loop (`i`)** goes from index `0` to `len(nums) - 2`. It stops one before the last element because the last element has no element after it to pair with.
2. **Inner loop (`j`)** starts at `i + 1` and goes to the end of the array. Starting at `i + 1` does two things:
   - It ensures the same element is never used twice (`i != j`).
   - It avoids checking the same pair twice (e.g. `(0, 1)` and `(1, 0)`).
3. For every pair, check whether `nums[i] + nums[j] == target`.
4. As soon as a matching pair is found, return the indices immediately. Since the problem guarantees exactly one solution, no further searching is needed.

### Dry Run

`nums = [3, 2, 4]`, `target = 6`

| i | j | nums[i] + nums[j] | Match? |
|---|---|-------------------|--------|
| 0 | 1 | 3 + 2 = 5         | No     |
| 0 | 2 | 3 + 4 = 7         | No     |
| 1 | 2 | 2 + 4 = 6         | Yes, return `(1, 2)` |

### Complexity Analysis

- **Time Complexity: O(n²).** In the worst case (the matching pair is at the end), every pair is checked, which is \(n(n-1)/2\) comparisons.
- **Space Complexity: O(1).** Only two loop variables are used; no extra data structures are created.

### Submission Metrics

| Metric  | Value    | Beats   |
|---------|----------|---------|
| Runtime | 1642 ms  | 26.86%  |
| Memory  | 17.25 MB | 100.00% |

The metrics match the complexity analysis: memory usage is minimal because no extra storage is used, but the runtime is slow because of the nested loops' quadratic behavior.

### Notes

- The function returns a **tuple** `(i, j)` instead of a **list** `[i, j]`. LeetCode accepts this, but `return [i, j]` would match the declared return type `List[int]` exactly.

## Possible Improvement: One-Pass Hash Map

The runtime can be brought down to **O(n)** by trading a little memory for speed. While iterating, store each number's index in a dictionary. For each number, check whether its **complement** (`target - num`) has already been seen.

```python
from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
```

| Approach     | Time  | Space |
|--------------|-------|-------|
| Brute Force  | O(n²) | O(1)  |
| Hash Map     | O(n)  | O(n)  |

Dictionary lookups are O(1) on average, so each element is processed in constant time, giving a much faster runtime at the cost of O(n) extra memory.
