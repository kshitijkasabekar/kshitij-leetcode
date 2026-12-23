# 217. Contains Duplicate

## Problem

Given an integer array `nums`, return `True` if any value appears **at least twice** in the array, and `False` if every element is distinct.

**Example:**

```
Input:  nums = [1, 2, 3, 1]
Output: True
Explanation: 1 appears at indices 0 and 3.
```

## Approach: Hash Set of Seen Values

Walk through the array once, remembering every value seen so far in a set. If the current value is already in the set, it has appeared before, so a duplicate exists. If the loop finishes without that happening, all values are distinct.

### Code

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        dup_elements = set()
        for i in range(len(nums)):
            if nums[i] in dup_elements:
                return True
            dup_elements.add(nums[i])

        return False
```

### How It Works

1. **`dup_elements`** starts empty and stores the values seen so far.
2. **For each index `i`**, check whether `nums[i]` is already in the set.
   - **If it is**, return `True` immediately. The rest of the array doesn't need to be checked.
   - **If it isn't**, add it to the set and continue.
3. **If the loop ends**, no value was repeated, so return `False`.

The check happens **before** the add. If the order were reversed, every element would find itself in the set and the function would return `True` for any non-empty array.

### Why It's Correct

Before index `i` is processed, the set contains exactly the values in `nums[0:i]`. So `nums[i]` is in the set if and only if the same value occurred at an earlier index. Any duplicate pair is therefore detected when its second occurrence is reached, and `True` is never returned without a real duplicate.

### Dry Run

`nums = [1, 2, 3, 1]`

| i | nums[i] | Set before check | Already seen? | Action         |
|---|---------|------------------|---------------|----------------|
| 0 | 1       | {}               | No            | Add 1          |
| 1 | 2       | {1}              | No            | Add 2          |
| 2 | 3       | {1, 2}           | No            | Add 3          |
| 3 | 1       | {1, 2, 3}        | Yes           | Return `True`  |

### Complexity Analysis

Let `n = len(nums)`.

- **Time Complexity: O(n) on average.** Each element needs one set lookup and at most one insert, both O(1) on average. The loop can stop early when a duplicate is found.
- **Space Complexity: O(n).** If all elements are distinct, the set ends up holding all `n` values.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 20 ms    | 31.55% |
| Memory  | 33.05 MB | 51.58% |

### Notes

- The index `i` is only used to read `nums[i]`, so `for num in nums:` would be simpler and more idiomatic.
- The set holds the values **seen so far**, not the duplicates, so a name like `seen` would describe it better than `dup_elements`.

## Comparison With Other Approaches

| Approach                                   | Time       | Space    | Notes |
|--------------------------------------------|------------|----------|-------|
| Brute force (compare every pair)           | O(n²)      | O(1)     | Too slow for large inputs |
| Sort, then compare neighbours              | O(n log n) | O(n)     | Python's sort can use O(n) extra space |
| **Hash set with early exit (this solution)** | **O(n)** | **O(n)** | Stops at the first duplicate |
| `len(set(nums)) != len(nums)`              | O(n)       | O(n)     | One line, but always processes the whole array |

The one-line version has the same complexity. It can be faster when there are no duplicates because the set is built in C, while the loop can win when a duplicate appears early.
