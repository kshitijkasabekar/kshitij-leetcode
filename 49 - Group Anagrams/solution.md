# 49. Group Anagrams

## Problem

Given an array of strings `strs`, **group the anagrams together**. The groups can be returned in any order, and the strings inside each group can be in any order.

Two strings are anagrams if they contain the **same characters with the same counts**, just in a different order.

**Example:**

```
Input:  strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
Explanation:
  "eat", "tea", and "ate" are anagrams of each other.
  "tan" and "nat" are anagrams of each other.
  "bat" has no anagram in the list, so it forms its own group.
```

## Approach: Sorted String as a Hash Map Key

Two strings are anagrams **if and only if sorting their characters produces the same string**. For example, both `"eat"` and `"tea"` become `"aet"` when sorted.

So the sorted version of each word can be used as a dictionary key. Every word is appended to the list stored under its key, and words that are anagrams of each other end up in the same list.

### Code

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)

        return list(groups.values())
```

### How It Works

1. **`groups`** is a dictionary mapping each sorted key to the list of words that produce it.
2. **For each `word`** in `strs`:
   - `sorted(word)` returns the word's characters in alphabetical order as a list, such as `['a', 'e', 't']`.
   - `"".join(...)` turns that list back into a string, `"aet"`, which can be used as a dictionary key.
3. **If the key is new**, create an empty list for it. Without this step, appending would raise a `KeyError`.
4. **Append `word`** to the list for its key. The original word is stored, not the sorted one.
5. **Return `list(groups.values())`**, the collection of all groups.

### Why It's Correct

- **Anagrams share a key.** If two words contain the same characters with the same counts, sorting them gives the same result, so they land in the same group.
- **Non-anagrams have different keys.** If two words differ in even one character count, their sorted forms differ, so they can never be placed in the same group.

Together, these mean each group contains exactly one complete set of anagrams.

### Dry Run

`strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`

| word  | sorted key | Is key new? | `groups` after this word |
|-------|------------|-------------|--------------------------|
| `eat` | `aet`      | Yes         | `{aet: [eat]}` |
| `tea` | `aet`      | No          | `{aet: [eat, tea]}` |
| `tan` | `ant`      | Yes         | `{aet: [eat, tea], ant: [tan]}` |
| `ate` | `aet`      | No          | `{aet: [eat, tea, ate], ant: [tan]}` |
| `nat` | `ant`      | No          | `{aet: [eat, tea, ate], ant: [tan, nat]}` |
| `bat` | `abt`      | Yes         | `{aet: [eat, tea, ate], ant: [tan, nat], abt: [bat]}` |

Answer: **`[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`**. The order of groups and of words inside a group may differ from the example output, which the problem allows.

### Complexity Analysis

Let `n = len(strs)` and `k` be the maximum length of a word.

- **Time Complexity: O(n · k log k).** Each word is sorted in O(k log k), and building and looking up the key takes O(k).
- **Space Complexity: O(n · k).** The dictionary and its lists store every input word, plus a key of length up to `k` for each distinct group.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 12 ms    | 74.08% |
| Memory  | 21.94 MB | 65.83% |

### Notes

- `List` comes from the `typing` module, but `solution.py` doesn't import it. LeetCode's Python environment makes `List` available, so the submission is accepted. Adding `from typing import List` would make the file work anywhere.
- The new-key check can be replaced with `groups.setdefault(key, [])` or `collections.defaultdict(list)`, which creates the empty list automatically:

```python
from collections import defaultdict

groups = defaultdict(list)
for word in strs:
    groups["".join(sorted(word))].append(word)
```

## Comparison With Other Approaches

| Approach                                          | Time             | Space    | Notes |
|---------------------------------------------------|------------------|----------|-------|
| Compare every word with every existing group      | O(n² · k)        | O(n · k) | Too slow for large inputs |
| **Sorted string as key (this solution)**          | **O(n · k log k)** | **O(n · k)** | Simple and fast in practice |
| Character-count tuple as key                      | O(n · k)         | O(n · k) | Counts 26 letters per word, so sorting is avoided |

The character-count key is better in theory, because building it is linear in the word length instead of O(k log k). With the constraint of at most 100 characters per word, sorting is still fast enough, as the runtime result shows.
