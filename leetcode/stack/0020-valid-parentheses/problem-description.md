# 20. Valid Parentheses

Easy

Decide whether a string of brackets is well formed. Every closing bracket must match an earlier opening bracket of the same kind, and pairs must be properly nested: a pair cannot cross another pair.

### Example 1

**Input:**
```text
s = "()"
```

**Output:**
```text
true
```

### Example 2

**Input:**
```text
s = "()[]{}"
```

**Output:**
```text
true
```

### Example 3

**Input:**
```text
s = "(]"
```

**Output:**
```text
false
```

### Example 4

**Input:**
```text
s = "([])"
```

**Output:**
```text
true
```

### Example 5

**Input:**
```text
s = "([)]"
```

**Output:**
```text
false
```

## Constraints

- `1 <= s.length <= 10^4`.
- `s` contains only `()[]{}`.

Source: [LeetCode](https://leetcode.com/problems/valid-parentheses/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/20/). Examples, bounds, and API checked against the pinned mirror.
