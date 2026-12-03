# 150. Evaluate Reverse Polish Notation

Medium

Evaluate the valid expression in reverse Polish notation given by `tokens`. An operator follows its two operands; those operands may themselves be expressions. Operators are `+`, `-`, `*`, and `/`.

Division truncates toward zero, not toward negative infinity. There is no division by zero. The answer and every intermediate result fit in a signed 32-bit integer.

### Example 1

**Input:**
```text
tokens = ["2","1","+","3","*"]
```

**Output:**
```text
9
```

### Example 2

**Input:**
```text
tokens = ["4","13","5","/","+"]
```

**Output:**
```text
6
```

### Example 3

**Input:**
```text
tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
```

**Output:**
```text
22
```

## Constraints

- `1 <= tokens.length <= 10^4`.
- Each token is an operator or an integer in `[-200, 200]`.
- The token sequence is a valid expression.

Source: [LeetCode](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/150/). Examples, bounds, and API checked against the pinned mirror.
