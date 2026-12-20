# 52. N-Queens II

## Problem

The **n-queens** puzzle is the problem of placing `n` queens on an `n x n` chessboard so that no two queens attack each other.

A queen attacks any piece in the same **row**, **column**, or **diagonal**. Given an integer `n`, return the **number of distinct solutions** to the n-queens puzzle.

Unlike [51. N-Queens](../51%20-%20N%20-%20Queens/solution.md), the boards themselves are not required; only the count is returned.

**Example:**

```
Input:  n = 4
Output: 2
Explanation: There are exactly two distinct ways to place 4 queens so that none of them attack each other.
```

## Approach: Backtracking with Occupied Columns and Diagonals

The search is the same backtracking used for N-Queens. Place **exactly one queen per row**, so row conflicts cannot happen. For each row, try every column that is still safe, recurse, then undo the placement.

Three sets track the lines already occupied:

- `cols`: used columns
- `posDiag`: diagonals where `r + c` is constant
- `negDiag`: diagonals where `r - c` is constant

When the recursion reaches row `n`, every queen has been placed safely, so that arrangement is one valid solution. This solution still builds a snapshot of the board and appends it to `res`, then returns `len(res)`.

### Code

```python
class Solution:
    def totalNQueens(self, n: int):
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
        return len(res)
```

### How It Works

1. **Setup**
   - `board` is an `n x n` grid filled with `'.'`.
   - `cols`, `posDiag`, and `negDiag` record which lines already contain a queen.
   - `res` stores every completed board so it can be counted at the end.

2. **`backtrack(r)` tries to place a queen in row `r`.**
   - If `r == n`, convert the current board to strings and append it to `res`.

3. **Try every column `c` in row `r`.**
   - Skip `c` if column `c`, diagonal `r + c`, or diagonal `r - c` is already taken.
   - Otherwise place `'Q'` and mark those three lines as occupied.

4. **Recurse** with `backtrack(r + 1)`.

5. **Backtrack.** Remove the queen and unmark the column and both diagonals, then try the next column.

6. After `backtrack(0)` finishes, return the number of stored boards, `len(res)`.

### Why the Diagonal Sets Work

Two squares `(r1, c1)` and `(r2, c2)` share a diagonal exactly when:

\[
|r1 - r2| = |c1 - c2|
\]

That is true if and only if `r1 - c1 = r2 - c2` or `r1 + c1 = r2 + c2`. Membership in `negDiag` (`r - c`) and `posDiag` (`r + c`) therefore detects every diagonal attack in **O(1)** time.

One queen per row, plus rejecting any column or diagonal already in use, means every finished board is a valid placement. Every legal column choice is tried and later undone, so every distinct solution is counted once.

### Dry Run

`n = 4`. Columns are tried from `0` upward; unsafe squares are skipped.

| Row | What happens | `res` size |
|-----|----------------|------------|
| 0–3 | Queen at `(0, 0)`, then `(1, 2)`, but row 2 has no safe column. Backtrack. | 0 |
| 1–3 | Queen at `(1, 3)`, then `(2, 1)`, but row 3 has no safe column. Backtrack. | 0 |
| 0–3 | Queen at `(0, 1)`, `(1, 3)`, `(2, 0)`, `(3, 2)`: all rows filled. | 1 |
| 0–3 | Queen at `(0, 2)`, `(1, 0)`, `(2, 3)`, `(3, 1)`: all rows filled. | 2 |
| 0   | Queen at `(0, 3)` mirrors the first branch and finds no new solution. | 2 |

The first completed board is:

```
.Q..
...Q
Q...
..Q.
```

The second is:

```
..Q.
Q...
...Q
.Q..
```

Return value: **2**.

### Complexity Analysis

Each row must choose a distinct column, so the search is closer to permutations of columns than to `n^n`. Diagonal checks prune most of those candidates early.

- **Time Complexity: O(n!).** Conflict checks with the sets are O(1). In this implementation, every completed solution also copies the board in O(n²), which does not change the exponential bound.
- **Space Complexity: O(n² + S · n²).** The board and recursion use O(n²) and O(n). Storing every solution costs extra space proportional to the number of solutions `S`. For this problem the boards are discarded after counting, so that extra storage is unnecessary.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 10 ms    | 28.56% |
| Memory  | 19.66 MB | 6.55%  |

### Notes

- `board` and `res` exist only because the code reuses the N-Queens I logic. Problem 52 needs the count, not the layouts, so a counter is enough:

```python
count = 0
# inside backtrack, when r == n:
count += 1
return
# ...
return count
```

The placement, diagonal checks, and undo steps stay the same. Skipping the board copy reduces work and memory, which is the main difference between this submission and a count-only version.

## Comparison With Other Approaches

| Approach                                              | Time        | Space        | Notes |
|-------------------------------------------------------|-------------|--------------|-------|
| Enumerate every cell combination, then validate       | O(n^{2n})   | O(n²)        | Impractical |
| Backtrack, scan the board for attacks each time       | O(n! · n)   | O(n²)        | Correct, but slower conflict checks |
| Backtrack + sets, store every board (this solution)   | O(n! + S·n²)| O(S · n²)    | Reuses N-Queens I; extra work to build boards |
| **Backtrack + sets, increment a counter**             | **O(n!)**   | **O(n²)**    | Same search, returns the count directly |
