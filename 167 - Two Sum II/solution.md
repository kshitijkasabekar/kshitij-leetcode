# 167. Two Sum II - Input Array Is Sorted

## Problem

Given a **1-indexed** array of integers `numbers` that is **sorted in non-decreasing order**, find two numbers that add up to a given `target`. Return their indices as `[index1, index2]` where `1 <= index1 < index2 <= numbers.length`.

- Each input has **exactly one** solution.
- The same element may not be used twice.
- The solution must use **only constant extra space**.

**Example:**

```
Input:  numbers = [2, 7, 11, 15], target = 9
Output: [1, 2]
Explanation: 2 + 7 = 9, so index1 = 1 and index2 = 2 (1-indexed)
```

## Approach: Two Pointers

Because the array is **sorted**, there's no need to check every pair (as in the brute force for [Two Sum](../1%20-%20Two%20Sum/solution.md)) or to use a hash map. Instead, place one pointer at each end of the array and move them toward each other based on how the current sum compares to `target`.

### Code

```python
from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            curr = numbers[left] + numbers[right]

            if curr == target:
                return [left + 1, right + 1]
            elif curr < target:
                left += 1
            else:
                right -= 1
```

### How It Works

1. Start `left` at the first index (smallest value) and `right` at the last index (largest value).
2. While `left < right`, compute `curr = numbers[left] + numbers[right]`.
3. Compare `curr` with `target`:
   - **`curr == target`**: the pair is found. Return `[left + 1, right + 1]`; the `+ 1` converts from Python's 0-based indices to the problem's 1-based indices.
   - **`curr < target`**: the sum is too small. The only way to increase it is to move `left` one step right to a larger (or equal) value.
   - **`curr > target`**: the sum is too large. The only way to decrease it is to move `right` one step left to a smaller (or equal) value.
4. The condition `left < right` guarantees the same element is never used twice.

### Why It's Correct

Each pointer move discards a value that **cannot** be part of the answer:

- If `numbers[left] + numbers[right] < target`, then `numbers[left]` paired with any element at or before `right` is also too small (all those elements are `<= numbers[right]`). So `numbers[left]` can be safely discarded.
- If `numbers[left] + numbers[right] > target`, then `numbers[right]` paired with any element at or after `left` is also too large (all those elements are `>= numbers[left]`). So `numbers[right]` can be safely discarded.

Since a valid answer is guaranteed and it is never skipped, the pointers will eventually land on it.

### Dry Run

`numbers = [2, 3, 4, 7, 11]`, `target = 10`

| left | right | numbers[left] + numbers[right] | Action |
|------|-------|--------------------------------|--------|
| 0    | 4     | 2 + 11 = 13                    | Too large, `right -= 1` |
| 0    | 3     | 2 + 7 = 9                      | Too small, `left += 1` |
| 1    | 3     | 3 + 7 = 10                     | Match, return `[2, 4]` |

### Complexity Analysis

- **Time Complexity: O(n).** Each iteration moves one pointer one step closer to the other, so there are at most `n - 1` iterations.
- **Space Complexity: O(1).** Only two pointers and one temporary sum are used, which satisfies the problem's constant-space requirement.

### Submission Metrics

| Metric  | Value | Beats |
|---------|-------|-------|
| Runtime | _TBD_ | _TBD_ |
| Memory  | _TBD_ | _TBD_ |

## Comparison With Other Approaches

| Approach                        | Time       | Space | Uses sorted order? |
|---------------------------------|------------|-------|--------------------|
| Brute force (check every pair)  | O(n²)      | O(1)  | No                 |
| Hash map                        | O(n)       | O(n)  | No                 |
| Binary search for complement    | O(n log n) | O(1)  | Yes                |
| **Two pointers (this solution)** | **O(n)**   | **O(1)** | **Yes**         |

The two-pointer approach is optimal here: it matches the hash map's linear time while meeting the constant-space requirement, which the hash map approach does not.
