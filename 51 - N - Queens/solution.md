# 51. N-Queens

## Problem

The **n-queens** puzzle is the problem of placing `n` queens on an `n x n` chessboard so that no two queens attack each other.

A queen attacks any piece in the same **row**, **column**, or **diagonal**. Given an integer `n`, return **all distinct solutions**. Each solution is a board representation where `'Q'` marks a queen and `'.'` marks an empty square.

**Example:**

```
Input:  n = 4
Output:
[
  [".Q..",
   "...Q",
   "Q...",
   "..Q."],

  ["..Q.",
   "Q...",
   "...Q",
   ".Q.."]
]
Explanation: There are exactly two distinct ways to place 4 queens so that none of them attack each other.
```

## Approach: Backtracking with Occupied Columns and Diagonals

Place **exactly one queen per row**. That automatically prevents row conflicts, so each recursive step only needs to pick a column for the current row.

For a candidate square `(r, c)` to be safe, all of these must be free:

- column `c`
- the diagonal where `r + c` is constant (one direction)
- the diagonal where `r - c` is constant (the other direction)

Three sets (`cols`, `posDiag`, `negDiag`) track which of those lines are already occupied. If a square is occupied on any of them, skip it. Otherwise place the queen, recurse to the next row, then **undo** the placement (backtrack) and try the next column.

When the recursion reaches row `n`, every queen has been placed safely, so the current board is copied into the result.

### Code

```python
class Solution:
    def solveNQueens(self, n: int):
        res = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        posDiag = set()
        negDiag = set()

        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                if c in cols or (r + c) in posDiag or (r - c) in negDiag:
                    continue

                board[r][c] = "Q"
                cols.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)

                backtrack(r + 1)

                board[r][c] = "."
                cols.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)

        backtrack(0)
        return res
```

### How It Works

1. **Setup**
   - `board` is an `n x n` grid filled with `'.'`.
   - `cols` stores columns that already contain a queen.
   - `posDiag` stores values of `r + c` for placed queens.
   - `negDiag` stores values of `r - c` for placed queens.
   - `res` collects every completed board.

2. **`backtrack(r)` tries to place a queen in row `r`.**
   - If `r == n`, all rows are filled. Convert each board row to a string and append that snapshot to `res`.

3. **Try every column `c` in row `r`.**
   - Skip `c` if column `c`, diagonal `r + c`, or diagonal `r - c` is already taken.
   - Otherwise place `'Q'` and mark those three lines as occupied.

4. **Recurse** with `backtrack(r + 1)` to place the remaining queens.

5. **Backtrack.** Remove the queen and unmark the column and both diagonals, then continue to the next column in the same row.

6. Start from `backtrack(0)` and return `res`.

### Why the Diagonal Sets Work

Two squares `(r1, c1)` and `(r2, c2)` lie on the same diagonal exactly when:

\[
|r1 - r2| = |c1 - c2|
\]

That identity holds if and only if either `r1 - c1 = r2 - c2` or `r1 + c1 = r2 + c2`. Checking membership in `negDiag` (`r - c`) and `posDiag` (`r + c`) therefore detects every diagonal attack in **O(1)** time, without scanning the board.

Because there is at most one queen per row, and every placement is rejected unless its column and both diagonals are free, a finished board has no two queens attacking each other. Every column choice is tried (and later undone), so every valid distinct arrangement is found.

### Dry Run

`n = 4`. Each row is tried from column `0` upward. Invalid placements are skipped immediately.

| Row | Column tries                         | Result |
|-----|--------------------------------------|--------|
| 0   | `c = 0`                              | Place queen at `(0, 0)` |
| 1   | `c = 0, 1` blocked; `c = 2` is safe  | Place queen at `(1, 2)` |
| 2   | every column attacks                 | Backtrack: remove `(1, 2)`, try `c = 3` |
| 1   | `c = 3` is safe                      | Place queen at `(1, 3)` |
| 2   | `c = 1` is safe                      | Place queen at `(2, 1)` |
| 3   | every column attacks                 | Backtrack all the way; try `c = 1` in row 0 |
| 0   | `c = 1`                              | Place queen at `(0, 1)` |
| 1   | `c = 3` is safe                      | Place queen at `(1, 3)` |
| 2   | `c = 0` is safe                      | Place queen at `(2, 0)` |
| 3   | `c = 2` is safe                      | Place queen at `(3, 2)` → record solution |

First completed board:

```
.Q..
...Q
Q...
..Q.
```

Continuing the search finds the second solution:

```
..Q.
Q...
...Q
.Q..
```

Placements with a queen in row 0 at columns `2` or `3` are mirrors of the two solutions above; after those branches fail or finish, the search is complete and `res` contains both boards.

### Complexity Analysis

A naive bound is `n` choices per row and `n` rows, giving O(n^n) placements. Column uniqueness means each row chooses a **different** column, so the search tree is closer to permutations of columns: at most `n!` candidate placements, and diagonal checks prune most of them early.

- **Time Complexity: O(n!).** For each of `n` rows, the algorithm tries columns and does O(1) conflict checks using the sets. Recording a solution copies the board in O(n²). The number of solutions is exponential, but much smaller than `n!` because of pruning.
- **Space Complexity: O(n²).** The board uses O(n²) space. The three sets and the recursion stack each use O(n). The result list stores every solution, which can also be exponential in the worst-case output size and is usually not counted as auxiliary space.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 9 ms     | 88.40% |
| Memory  | 19.67 MB | 32.80% |

## Comparison With Other Approaches

| Approach                                              | Time     | Space  | Notes |
|-------------------------------------------------------|----------|--------|-------|
| Place queens in every cell combination, then validate | O(n^{2n}) | O(n²) | Impractical; ignores the one-queen-per-row constraint |
| Backtrack, scan the board for attacks each time       | O(n! · n) | O(n²) | Correct, but each placement walks rows/diagonals |
| **Backtrack + column/diagonal sets (this solution)**  | **O(n!)** | **O(n²)** | Conflict checks are O(1) |

Using sets (or boolean arrays of size `n`, `2n-1`, and `2n-1`) is the standard optimization: the search still explores the same pruned tree, but deciding whether a square is safe no longer requires scanning the board.
