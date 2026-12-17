# 2. Add Two Numbers

## Problem

You are given two **non-empty** linked lists representing two non-negative integers. The digits are stored in **reverse order**, and each node contains a single digit. Add the two numbers and return the sum as a linked list, also in reverse order.

- You may assume the two numbers do not contain any leading zero, except the number 0 itself.

**Example:**

```
Input:  l1 = [2, 4, 3], l2 = [5, 6, 4]
Output: [7, 0, 8]
Explanation: 342 + 465 = 807
```

## Approach: Digit-by-Digit Addition with Carry

Because the digits are stored least-significant first, addition can be done in a single left-to-right pass over both lists, exactly like adding numbers by hand: add the current digits plus any carry, write the ones digit into the result, and keep the tens digit as the next carry.

A **dummy head** simplifies building the result list: new nodes are always appended after `current_node`, and the real answer starts at `dummy_node.next`. That avoids a special case for creating the first result node.

### Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy_node = ListNode()
        current_node = dummy_node
        carry = 0

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10
            current_node.next = ListNode(val)

            current_node = current_node.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy_node.next
```

### How It Works

1. **`dummy_node`** is a placeholder head. The first real digit will be attached as `dummy_node.next`.
2. **`current_node`** always points to the last node in the result so far.
3. **`carry`** holds the overflow (0 or 1) from the previous digit sum.
4. **Loop while there is work left.** Continue as long as either list still has nodes **or** a leftover carry remains (needed for cases like `5 + 5 → [0, 1]`).
5. **Read digits safely.** If a list has already ended, treat its digit as `0` so unequal-length lists are handled without padding.
6. **Compute the next digit.**
   - `val = v1 + v2 + carry` is in the range `[0, 19]`.
   - `carry = val // 10` becomes the carry for the next position.
   - `val = val % 10` is the single digit written into the new node.
7. **Advance.** Move `current_node` to the new node, and advance `l1` / `l2` when they still have nodes.
8. **Return `dummy_node.next`**, the head of the actual result list.

### Why It's Correct

At each step, the algorithm produces the same digit and carry that schoolbook addition would produce for that place value. The loop only stops when both inputs are exhausted and `carry` is 0, so every digit of the sum (including a final carry that creates an extra node) is written. Digits are already least-significant first, so no reversal is needed.

### Dry Run

`l1 = [2, 4, 3]` (342), `l2 = [5, 6, 4]` (465)

| Step | v1 | v2 | carry in | sum | digit written | carry out | Result so far |
|------|----|----|----------|-----|---------------|-----------|---------------|
| 1    | 2  | 5  | 0        | 7   | 7             | 0         | `[7]`         |
| 2    | 4  | 6  | 0        | 10  | 0             | 1         | `[7, 0]`      |
| 3    | 3  | 4  | 1        | 8   | 8             | 0         | `[7, 0, 8]`   |

Answer: **`[7, 0, 8]`** (807).

**Unequal lengths / final carry:** `l1 = [9, 9]`, `l2 = [1]`

| Step | v1 | v2 | carry in | sum | digit | carry out | Result so far |
|------|----|----|----------|-----|-------|-----------|---------------|
| 1    | 9  | 1  | 0        | 10  | 0     | 1         | `[0]`         |
| 2    | 9  | 0  | 1        | 10  | 0     | 1         | `[0, 0]`      |
| 3    | 0  | 0  | 1        | 1   | 1     | 0         | `[0, 0, 1]`   |

### Complexity Analysis

Let `n` and `m` be the lengths of `l1` and `l2`.

- **Time Complexity: O(max(n, m)).** Each iteration processes one digit from the longer list (or the leftover carry), so the loop runs at most `max(n, m) + 1` times.
- **Space Complexity: O(max(n, m)).** The output list has at most `max(n, m) + 1` nodes. Aside from the result, only a few pointers and an integer carry are used (O(1) auxiliary space).

### Submission Metrics

| Metric  | Value    | Beats  |
|---------|----------|--------|
| Runtime | 3 ms     | 84.34% |
| Memory  | 19.40 MB | 12.11% |

## Comparison With Other Approaches

| Approach                                      | Time           | Extra Space | Notes                                      |
|-----------------------------------------------|----------------|-------------|--------------------------------------------|
| Convert lists to integers, add, rebuild list  | O(max(n, m))   | O(max(n, m))| Easy to overflow / awkward for big ints    |
| **Digit-by-digit + dummy head (this solution)** | **O(max(n, m))** | **O(1)** aux | Handles unequal lengths and carry cleanly |

Building the sum digit by digit avoids relying on language-specific big-integer support and keeps the logic identical to how addition actually works.
