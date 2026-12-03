# 739. Daily Temperatures

Medium

For each day, return how many days forward you must wait for a strictly warmer temperature. Return zero if there is no warmer future day. Answers must follow the input day order; equal temperatures are not warmer.

### Example 1

**Input:**
```text
temperatures = [73,74,75,71,69,72,76,73]
```

**Output:**
```text
[1,1,4,2,1,1,0,0]
```

### Example 2

**Input:**
```text
temperatures = [30,40,50,60]
```

**Output:**
```text
[1,1,1,0]
```

### Example 3

**Input:**
```text
temperatures = [30,60,90]
```

**Output:**
```text
[1,1,0]
```

## Constraints

- `1 <= temperatures.length <= 10^5`.
- `30 <= temperatures[i] <= 100`.

Source: [LeetCode](https://leetcode.com/problems/daily-temperatures/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/739/). Examples, bounds, and API checked against the pinned mirror.
