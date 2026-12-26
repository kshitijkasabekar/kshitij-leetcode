# kshitij-leetcode

LeetCode solutions in Python. Each problem lives in its own folder with:

- `solution.py` — the submitted solution
- `solution.md` — problem statement, approach, walkthrough, complexity, and submission metrics

## Solutions

| # | Problem | Difficulty | Approach | Time | Space | Runtime | Memory |
|---|---------|------------|----------|------|-------|---------|--------|
| 1 | [Two Sum](./1%20-%20Two%20Sum/solution.md) | Easy | Brute force | O(n²) | O(1) | 1642 ms (26.86%) | 17.25 MB (100.00%) |
| 2 | [Add Two Numbers](./2%20-%20Add%20Two%20Numbers/solution.md) | Medium | Digit-by-digit addition with carry | O(max(n, m)) | O(1) aux | 3 ms (84.34%) | 19.40 MB (12.11%) |
| 3 | [Longest Substring Without Repeating Characters](./3%20-%20Longest%20Substring%20without%20repeating%20characters/solution.md) | Medium | Sliding window + set | O(n) | O(min(n, Σ)) | 209 ms (60.96%) | 19.90 MB (60.94%) |
| 30 | [Substring with Concatenation of All Words](./30%20-%20Substring%20with%20concatenation%20of%20all%20words/solution.md) | Hard | Sliding window over word-sized steps | O(n · k) | O(m · k) | 27 ms (44.66%) | 19.87 MB (39.64%) |
| 49 | [Group Anagrams](./49%20-%20Group%20Anagrams/solution.md) | Medium | Sorted string as hash map key | O(n · k log k) | O(n · k) | 12 ms (74.08%) | 21.94 MB (65.83%) |
| 51 | [N-Queens](./51%20-%20N%20-%20Queens/solution.md) | Hard | Backtracking + column/diagonal sets | O(n!) | O(n²) | 9 ms (88.40%) | 19.67 MB (32.80%) |
| 52 | [N-Queens II](./52%20-%20N%20-%20Queens%20II/solution.md) | Hard | Backtracking + column/diagonal sets | O(n!) | O(n² + S · n²) | 10 ms (28.56%) | 19.66 MB (6.55%) |
| 128 | [Longest Consecutive Sequence](./128%20-%20Longest%20Consecutive%20Sequence/solution.md) | Medium | Hash set + sequence starts | O(n) | O(n) | 49 ms (71.31%) | 36.53 MB (51.73%) |
| 167 | [Two Sum II - Input Array Is Sorted](./167%20-%20Two%20Sum%20II/solution.md) | Medium | Two pointers | O(n) | O(1) | — | — |
| 217 | [Contains Duplicate](./217%20-%20Contains%20Duplicate/solution.md) | Easy | Hash set | O(n) | O(n) | 20 ms (31.55%) | 33.05 MB (51.58%) |
| 238 | [Product of Array Except Self](./238%20-%20Product%20of%20Array%20Except%20Self/solution.md) | Medium | Prefix and suffix products | O(n) | O(1) | 18 ms (82.32%) | 24.89 MB (96.91%) |

Runtime and memory are from LeetCode submissions. Percentages are the share of submissions beaten. Two Sum II metrics are not recorded yet.

## Topics Covered

- Array
- Prefix Sum
- Hash Table
- Two Pointers
- Sliding Window
- String
- Sorting
- Linked List
- Math
- Backtracking
- Recursion

## Layout

```
kshitij-leetcode/
├── 1 - Two Sum/
├── 2 - Add Two Numbers/
├── 3 - Longest Substring without repeating characters/
├── 30 - Substring with concatenation of all words/
├── 49 - Group Anagrams/
├── 51 - N - Queens/
├── 52 - N - Queens II/
├── 128 - Longest Consecutive Sequence/
├── 167 - Two Sum II/
├── 217 - Contains Duplicate/
└── 238 - Product of Array Except Self/
```

If you find this repo helpful, please give it a star.
