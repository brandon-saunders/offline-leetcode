# 853. Car Fleet

Medium

Cars start at the distinct positions in `position` and drive toward mile `target`, initially at the corresponding positive speeds in `speed`. A car cannot pass one ahead of it. When it catches a slower car or fleet, they travel together at the fleet's slower speed.

A fleet can contain one car or several. Cars that first meet exactly at the target count as one fleet. Return the number of fleets that reach the target.

### Example 1

**Input:**
```text
target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]
```

**Output:**
```text
3
```

### Example 2

**Input:**
```text
target = 10, position = [3], speed = [3]
```

**Output:**
```text
1
```

### Example 3

**Input:**
```text
target = 100, position = [0,2,4], speed = [4,2,1]
```

**Output:**
```text
1
```

## Constraints

- `n == position.length == speed.length`.
- `1 <= n <= 10^5`.
- `0 < target <= 10^6`.
- `0 <= position[i] < target`; all positions are distinct.
- `0 < speed[i] <= 10^6`.

Source: [LeetCode](https://leetcode.com/problems/car-fleet/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/853/). Examples, bounds, and API checked against the pinned mirror.
