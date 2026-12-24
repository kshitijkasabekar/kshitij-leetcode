# 238. Product of Array Except Self

## Problem

Given an integer array `nums`, return an array `answer` such that `answer[i]` is the product of **all elements of `nums` except `nums[i]`**.

- The product of any prefix or suffix of `nums` is guaranteed to fit in a **32-bit** integer.
- The algorithm must run in **O(n)** time and must **not use division**.

**Follow-up:** Solve it with **O(1)** extra space. The output array does not count as extra space.

**Example:**

```
Input:  nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]
Explanation:
  answer[0] = 2 · 3 · 4 = 24
  answer[1] = 1 · 3 · 4 = 12
  answer[2] = 1 · 2 · 4 = 8
  answer[3] = 1 · 2 · 3 = 6
```

## Approach: Prefix Products, Then Suffix Products

The product of everything except `nums[i]` is exactly:

```
(product of all elements to the left of i) · (product of all elements to the right of i)
```

So two passes are enough:

1. **Left to right:** store in `answer[i]` the product of everything **before** `i`.
2. **Right to left:** multiply `answer[i]` by the product of everything **after** `i`.

Both products are tracked with a single running variable, so no extra arrays are needed. This also avoids division, which would break when the array contains zeros.

### Code

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n
        
        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]
            
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]
            
        return answer
```

### How It Works

1. **Initialize** `answer` to `n` ones and set `prefix = 1`.
2. **Prefix pass.** For each index `i` from left to right:
   - `prefix` currently holds the product of `nums[0..i-1]`, so store it in `answer[i]`.
   - Then multiply `prefix` by `nums[i]`, so it is ready for the next index.
   - At `i = 0` there is nothing to the left, so `answer[0] = 1`.
3. **Suffix pass.** Set `suffix = 1` and go from right to left:
   - `suffix` holds the product of `nums[i+1..n-1]`, so multiply it into `answer[i]`. Now `answer[i]` is left product × right product.
   - Then multiply `suffix` by `nums[i]`.
   - At `i = n - 1` there is nothing to the right, so `answer[n-1]` is multiplied by `1`.
4. **Return `answer`.**

The order inside each loop matters: the running product is **used first and updated afterwards**, so `nums[i]` is never included in its own answer.

### Why It's Correct

After the first pass, `answer[i] = nums[0] · nums[1] · ... · nums[i-1]`. After the second pass, that value has been multiplied by `nums[i+1] · ... · nums[n-1]`. Their product includes every element exactly once except `nums[i]`.

Zeros are handled naturally. If there is one zero, only the position of the zero gets a non-zero answer (the product of everything else). If there are two or more zeros, every answer is `0`.

### Dry Run

`nums = [1, 2, 3, 4]`

**Prefix pass** (`prefix` starts at 1):

| i | prefix before | answer[i] | prefix after |
|---|---------------|-----------|--------------|
| 0 | 1             | 1         | 1 · 1 = 1    |
| 1 | 1             | 1         | 1 · 2 = 2    |
| 2 | 2             | 2         | 2 · 3 = 6    |
| 3 | 6             | 6         | 6 · 4 = 24   |

After this pass, `answer = [1, 1, 2, 6]`.

**Suffix pass** (`suffix` starts at 1):

| i | suffix before | answer[i] before × after | suffix after |
|---|---------------|--------------------------|--------------|
| 3 | 1             | 6 × 1 = 6                | 1 · 4 = 4    |
| 2 | 4             | 2 × 4 = 8                | 4 · 3 = 12   |
| 1 | 12            | 1 × 12 = 12              | 12 · 2 = 24  |
| 0 | 24            | 1 × 24 = 24              | 24 · 1 = 24  |

Answer: **`[24, 12, 8, 6]`**.

**With a zero:** `nums = [-1, 1, 0, -3, 3]` gives `[0, 0, 9, 0, 0]`.

### Complexity Analysis

Let `n = len(nums)`.

- **Time Complexity: O(n).** Two linear passes, each doing constant work per element.
- **Space Complexity: O(1) extra.** Only `prefix`, `suffix`, and `n` are used beyond the output array, which meets the follow-up.

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 18 ms    | 82.32% |
| Memory  | 24.89 MB | 96.91% |

## Comparison With Other Approaches

| Approach                                        | Time  | Extra Space | Notes |
|-------------------------------------------------|-------|-------------|-------|
| Brute force (multiply all others for each `i`)   | O(n²) | O(1)        | Too slow for large inputs |
| Total product ÷ `nums[i]`                       | O(n)  | O(1)        | Uses division, which the problem forbids; also fails with zeros |
| Separate prefix and suffix arrays               | O(n)  | O(n)        | Correct and easy to follow |
| **Prefix/suffix written into `answer` (this solution)** | **O(n)** | **O(1)** | Meets both the time limit and the follow-up |

Storing the left products directly in `answer` and folding in the right products on the way back gives the same result as two auxiliary arrays, without the extra memory.
