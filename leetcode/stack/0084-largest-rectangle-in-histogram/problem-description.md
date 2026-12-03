# 84. Largest Rectangle in Histogram

Hard

Each entry in `heights` is the height of a histogram bar of width one. Return the largest area of an axis-aligned rectangle contained in the histogram.

### Example 1

**Input:**
```text
heights = [2,1,5,6,2,3]
```

**Output:**
```text
10
```

**Explanation:** The bars of heights 5 and 6 support a rectangle of height 5 and width 2, giving area 10.

| Bar index (0-based) | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Height | 2 | 1 | 5 | 6 | 2 | 3 |
| Height used by the area-10 rectangle | — | — | 5 | 5 | — | — |

### Example 2

**Input:**
```text
heights = [2,4]
```

**Output:**
```text
4
```

## Constraints

- `1 <= heights.length <= 10^5`.
- `0 <= heights[i] <= 10^4`.

Source: [LeetCode](https://leetcode.com/problems/largest-rectangle-in-histogram/) · [Public statement mirror](https://leetcode.doocs.org/en/lc/84/). Examples, bounds, and API checked against the pinned mirror.
