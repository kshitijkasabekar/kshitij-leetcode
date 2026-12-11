# 30. Substring with Concatenation of All Words

## Problem

Given a string `s` and an array of strings `words`, where **all strings in `words` have the same length**, return all starting indices of substrings in `s` that are a **concatenation of every word in `words` exactly once**, in any order.

- `words` may contain duplicates; each copy must be used exactly once.
- The answer can be returned in any order.

**Example:**

```
Input:  s = "barfoothefoobarman", words = ["foo", "bar"]
Output: [0, 9]
Explanation:
  s[0:6]  = "barfoo" = "bar" + "foo"
  s[9:15] = "foobar" = "foo" + "bar"
```

## Approach: Sliding Window Over Word-Sized Steps

A naive solution would check every starting index in `s`, split the next `len(words) * word_len` characters into words, and compare them against `words`. That repeats a lot of work.

The key observation is that since every word has the same length `word_len`, any valid concatenation is a sequence of back-to-back `word_len`-sized chunks. So `s` can be read in **word-sized steps**, and a sliding window of words can be maintained instead of characters.

A valid window can start at any character index, but stepping by `word_len` only visits indices with the same remainder mod `word_len`. So the algorithm runs **one sliding window for each starting offset** `0, 1, ..., word_len - 1`, which together cover every possible alignment.

### Code

```python
from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []

        word_len = len(words[0])
        total_len = word_len * len(words)
        word_count = Counter(words)
        n = len(s)
        res = []

        for i in range(word_len):
            left = i
            seen = Counter()
            count = 0

            for j in range(i, n - word_len + 1, word_len):
                word = s[j:j + word_len]
                if word in word_count:
                    seen[word] += 1
                    count += 1

                    while seen[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len

                    if count == len(words):
                        res.append(left)
                else:
                    seen.clear()
                    count = 0
                    left = j + word_len

        return res
```

### How It Works

1. **Setup**
   - `word_len`: length of each word.
   - `word_count`: a `Counter` of how many times each word must appear.
   - `res`: the list of valid starting indices.

2. **One pass per offset.** For each `i` in `0 .. word_len - 1`:
   - `left` marks the start of the current window.
   - `seen` counts the words currently inside the window.
   - `count` is the total number of words inside the window.

3. **Expand the window.** `j` moves forward one word at a time, and `word = s[j:j + word_len]` is the next chunk.

4. **Case 1: `word` is one of the target words.**
   - Add it to the window (`seen[word] += 1`, `count += 1`).
   - **Shrink if over-used.** If `word` now appears more often than allowed, drop words from the left of the window until it's back within its limit. This keeps the window always valid (no word appears too many times).
   - **Record a match.** If `count == len(words)`, the window holds exactly the right words with the right frequencies, so `left` is a valid starting index.

5. **Case 2: `word` is not a target word.** No valid concatenation can include this chunk, so reset everything and start a new window right after it (`left = j + word_len`).

### Why the Window Is Always Valid

The `while` loop guarantees that every word in the window satisfies `seen[w] <= word_count[w]`. Under that condition, `count == len(words)` can only happen when `seen[w] == word_count[w]` for every word, which is exactly the definition of a valid concatenation.

After a match, the window doesn't need to be explicitly shrunk: adding the next valid word will push one word over its limit, and the `while` loop slides `left` forward automatically.

### Dry Run

`s = "barfoofoobarthefoobarman"`, `words = ["bar", "foo", "the"]`, so `word_len = 3` and `len(words) = 3`.

Offset `i = 0` (chunks: `bar foo foo bar the foo bar man`):

| j  | word  | Action                                                                 | left | count | res          |
|----|-------|------------------------------------------------------------------------|------|-------|--------------|
| 0  | `bar` | Add                                                                    | 0    | 1     | []           |
| 3  | `foo` | Add                                                                    | 0    | 2     | []           |
| 6  | `foo` | Add, `foo` over-used: drop `bar`, drop `foo`                           | 6    | 1     | []           |
| 9  | `bar` | Add                                                                    | 6    | 2     | []           |
| 12 | `the` | Add, `count == 3`: record                                              | 6    | 3     | [6]          |
| 15 | `foo` | Add, `foo` over-used: drop `foo`, `count == 3`: record                 | 9    | 3     | [6, 9]       |
| 18 | `bar` | Add, `bar` over-used: drop `bar`, `count == 3`: record                 | 12   | 3     | [6, 9, 12]   |
| 21 | `man` | Not a target word: reset                                               | 24   | 0     | [6, 9, 12]   |

Offsets `i = 1` and `i = 2` produce chunks like `arf`, `rfo`, ... which never match, so the final answer is `[6, 9, 12]`.

### Complexity Analysis

Let `n = len(s)`, `m = len(words)`, and `k = word_len`.

- **Time Complexity: O(n · k).** There are `k` offsets. In each, `j` visits about `n / k` positions and `left` also moves forward at most `n / k` times, so each offset does O(n / k) window operations. Each operation slices and hashes a `k`-character string in O(k). Total: `k · (n / k) · k = O(n · k)`.
- **Space Complexity: O(m · k).** `word_count` and `seen` each hold at most `m` distinct words of length `k`. The output list is not counted.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 27 ms    | 44.66% |
| Memory  | 19.87 MB | 39.64% |

### Notes

- `total_len` is computed but never used. It can be removed, or used for an early exit: `if total_len > n: return []`.

## Comparison With the Naive Approach

| Approach                                      | Time          | Space    |
|-----------------------------------------------|---------------|----------|
| Check every start index, rebuild a `Counter`  | O(n · m · k)  | O(m · k) |
| **Sliding window per offset (this solution)** | **O(n · k)**  | **O(m · k)** |

The naive approach re-examines up to `m` words for every one of the `n` starting positions. The sliding window reuses work from the previous position, so each word chunk is added and removed at most once per offset.
