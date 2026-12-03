# 155. Min Stack

Medium

Implement `MinStack` with the following methods. Every operation must take `O(1)` time.

- `MinStack()` creates an empty stack.
- `push(val)` adds `val` on top and returns nothing.
- `pop()` removes the top element and returns nothing.
- `top()` returns the top element without removing it.
- `getMin()` returns the smallest value currently in the stack.

### Example 1

**Input:**
```text
operations = ["MinStack","push","push","push","getMin","pop","top","getMin"]
arguments = [[],[-2],[0],[-3],[],[],[],[]]
```

**Output:**
```text
[null,null,null,null,-3,null,0,-2]
```

## Constraints

- `-2^31 <= val <= 2^31 - 1`.
- `pop`, `top`, and `getMin` are called only on nonempty stacks.
- At most `3 * 10^4` calls are made to the four methods.

Source: [LeetCode](https://leetcode.com/problems/min-stack/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/155/). Examples, bounds, and API checked against the pinned mirror.
