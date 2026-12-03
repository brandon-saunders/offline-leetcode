# 973. K Closest Points to Origin

Medium

Each entry `points[i] = [x_i,y_i]` describes a point in the Cartesian plane. Return the `k` points nearest to the origin `(0,0)` under Euclidean distance.

The output may be in any order. The selected set of points is guaranteed to be unique, disregarding output order.

### Example 1

**Input:** `points = [[1,3],[-2,2]], k = 1`

**Output:** `[[-2,2]]`

**Explanation:** The distances are sqrt(10) and sqrt(8), so (-2,2) is closer. The point comparison is shown below without requiring a coordinate-plane image.

| Point | Distance from (0,0) |
| --- | --- |
| (1,3) | sqrt(10) |
| (-2,2) | sqrt(8) |

### Example 2

**Input:** `points = [[3,3],[5,-1],[-2,4]], k = 2`

**Output:** `[[3,3],[-2,4]]`

**Explanation:** Returning the two points in the opposite order is also valid.

## Constraints

- `1 <= k <= len(points) <= 10^4`
- `-10^4 <= x_i, y_i <= 10^4`

Source: [LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/) · [public statement mirror](https://leetcode.doocs.org/en/lc/973/).
