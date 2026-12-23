# 128. Longest Consecutive Sequence

## Problem

Given an unsorted array of integers `nums`, return the length of the **longest sequence of consecutive values**. The values can appear anywhere in the array, in any order.

- The algorithm must run in **O(n)** time.

**Example:**

```
Input:  nums = [100, 4, 200, 1, 3, 2]
Output: 4
Explanation: The longest consecutive sequence is [1, 2, 3, 4].
```

## Approach: Hash Set, Counting Only From Sequence Starts

Put all numbers in a set so that checking whether a value exists takes O(1) on average. Then find the numbers that **start** a sequence and count upward from each one.

A number `num` starts a sequence exactly when `num - 1` is not in the set. Skipping every other number is what keeps the algorithm linear, because each sequence is counted only once.

### Code

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                count = 1

                while current + 1 in num_set:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest
```

### How It Works

1. **Build `num_set`.** This removes duplicates and gives fast lookups.
2. **Loop over the set**, not the original list, so repeated values are processed only once.
3. **Check for a sequence start.** If `num - 1` is in the set, `num` is in the middle or at the end of a sequence, so skip it.
4. **Count upward.** From a start, keep moving to `current + 1` while it exists, increasing `count` each time.
5. **Update `longest`** with the length of the sequence just counted.
6. **Return `longest`.** For an empty array the loop never runs, so the result is `0`.

### Why It's Correct

Every maximal consecutive sequence has exactly one smallest value, and that value's predecessor is not in the set. So each sequence is counted from its start exactly once, and the `while` loop continues until its last value. Since every sequence's full length is compared with `longest`, the maximum is returned.

### Dry Run

`nums = [100, 4, 200, 1, 3, 2]`

Sets have no guaranteed order; the original order is used here for readability.

| num | `num - 1` in set? | Action                        | count | longest |
|-----|-------------------|-------------------------------|-------|---------|
| 100 | 99: No            | Start; 101 is missing         | 1     | 1       |
| 4   | 3: Yes            | Skip                          | -     | 1       |
| 200 | 199: No           | Start; 201 is missing         | 1     | 1       |
| 1   | 0: No             | Start; count 1, 2, 3, 4       | 4     | 4       |
| 3   | 2: Yes            | Skip                          | -     | 4       |
| 2   | 1: Yes            | Skip                          | -     | 4       |

Answer: **4**.

### Complexity Analysis

Let `n = len(nums)`.

- **Time Complexity: O(n) on average.** Despite the nested loops, this is not O(n²). The `while` loop runs only from sequence starts, and each number belongs to exactly one sequence, so its total work across the whole `for` loop is at most `n` steps.
- **Space Complexity: O(n).** The set holds up to `n` distinct values.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 49 ms    | 71.31% |
| Memory  | 36.53 MB | 51.73% |

## Comparison With Other Approaches

| Approach                                   | Time       | Space    | Notes |
|--------------------------------------------|------------|----------|-------|
| Set, but count from every number           | O(n²)      | O(n)     | Recounts the same sequence many times |
| Sort, then scan                            | O(n log n) | O(n)     | Must skip duplicates; misses the O(n) requirement |
| **Set + sequence starts (this solution)**  | **O(n)**   | **O(n)** | Each sequence is counted once |

The `num - 1 not in num_set` check is the only difference between the first and last rows, and it takes the worst case from quadratic to linear.
