# 3. Longest Substring Without Repeating Characters

## Problem

Given a string `s`, find the length of the **longest substring** that contains no repeating characters.

**Example:**

```
Input:  s = "abcabcbb"
Output: 3
Explanation: The longest substring without repeating characters is "abc".
```

## Approach: Sliding Window with a Set

A substring is a contiguous slice of `s`. The goal is to find the longest one where every character appears at most once.

Maintain a window `[left, right]` that is always free of duplicates. Expand `right` one character at a time. Whenever the new character is already in the window, shrink from the left until the duplicate is gone, then expand again. Track the maximum window size seen along the way.

### Code

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        result = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            result = max(result, right - left + 1)

        return result
```

### How It Works

1. **`char_set`** holds the characters currently inside the window `[left, right]`.
2. **`right`** advances from `0` to `len(s) - 1`, expanding the window one character at a time.
3. **Before adding `s[right]`**, if it is already in `char_set`, shrink from the left:
   - Remove `s[left]` from the set.
   - Move `left` forward by one.
   - Repeat until `s[right]` is no longer in the set.
4. **Add `s[right]`** to the set. The window is now duplicate-free again.
5. **Update `result`** with the current window length `right - left + 1`.
6. After the loop, `result` is the length of the longest valid substring.

### Why It's Correct

The invariant is: after each iteration, `char_set` contains exactly the characters in `s[left:right+1]`, and they are all unique.

- Expanding adds a new character only after any previous occurrence of it has been removed from the left.
- Shrinking only removes characters that must leave for the window to stay valid.
- Every possible right endpoint is considered, and for each one the leftmost valid `left` is used, so the longest window ending at that `right` is recorded. The global maximum over all endpoints is therefore the answer.

### Dry Run

`s = "abcabcbb"`

| right | s[right] | Action                                      | left | char_set       | window   | result |
|-------|----------|---------------------------------------------|------|----------------|----------|--------|
| 0     | `a`      | Add                                         | 0    | {a}            | `a`      | 1      |
| 1     | `b`      | Add                                         | 0    | {a, b}         | `ab`     | 2      |
| 2     | `c`      | Add                                         | 0    | {a, b, c}      | `abc`    | 3      |
| 3     | `a`      | `a` already in set: remove `a`, left → 1; add | 1  | {b, c, a}      | `bca`    | 3      |
| 4     | `b`      | `b` already in set: remove `b`, left → 2; add | 2  | {c, a, b}      | `cab`    | 3      |
| 5     | `c`      | `c` already in set: remove `c`, left → 3; add | 3  | {a, b, c}      | `abc`    | 3      |
| 6     | `b`      | `b` already in set: remove `a`, left → 4; remove `b`, left → 5; add | 5 | {c, b} | `cb` | 3 |
| 7     | `b`      | `b` already in set: remove `c`, left → 6; remove `b`, left → 7; add | 7 | {b} | `b` | 3 |

Answer: **3** (`"abc"`).

### Complexity Analysis

Let `n = len(s)`.

- **Time Complexity: O(n).** Each index is visited at most twice: once by `right` and once by `left`. Set lookups, inserts, and deletes are O(1) on average for characters.
- **Space Complexity: O(min(n, Σ)).** The set holds at most one of each distinct character in the window, so its size is bounded by `n` and by the alphabet size Σ (e.g. 128 for ASCII, up to ~10⁵ for Unicode in the worst case).

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 209 ms   | 60.96% |
| Memory  | 19.90 MB | 60.94% |

## Comparison With Other Approaches

| Approach                                         | Time   | Space          |
|--------------------------------------------------|--------|----------------|
| Check every substring, test uniqueness           | O(n³)  | O(min(n, Σ))   |
| Expand from each start, stop at first duplicate  | O(n²)  | O(min(n, Σ))   |
| **Sliding window + set (this solution)**         | **O(n)** | **O(min(n, Σ))** |
| Sliding window + last-seen index map             | O(n)   | O(min(n, Σ))   |

A common variant stores the last index of each character in a map and jumps `left` directly past the previous occurrence instead of removing one character at a time. That also runs in O(n) and can do slightly less work per duplicate, but the asymptotic complexity is the same as this set-based window.
