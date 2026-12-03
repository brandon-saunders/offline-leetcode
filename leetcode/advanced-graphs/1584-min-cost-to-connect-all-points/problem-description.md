# 1584. Min Cost to Connect All Points

Medium

Each `points[i] = [x, y]` is a distinct point in the plane. You may connect any pair of points at cost `abs(x1 - x2) + abs(y1 - y2)`, their Manhattan distance.

Return the minimum total cost to connect all points so that exactly one simple path exists between each pair of points.

## Example 1

**Input:** `points = [[0,0],[2,2],[3,10],[5,2],[7,0]]`

**Output:** `20`

**Explanation:** One minimum-cost set of connections is shown below. Point indices refer to input order. The total is 20 and these links form a tree.

| Point-index pair | Manhattan cost |
| --- | ---: |
| 0–1 | 4 |
| 1–3 | 3 |
| 3–4 | 4 |
| 1–2 | 9 |

## Example 2

**Input:** `points = [[3,12],[-2,5],[-4,1]]`

**Output:** `18`

## Constraints

- `1 <= len(points) <= 1000`.
- Each point has two integer coordinates in `[-10⁶, 10⁶]`.
- No two points have the same coordinate pair.

Source: [LeetCode](https://leetcode.com/problems/min-cost-to-connect-all-points/) · [public statement mirror](https://leetcode.doocs.org/en/lc/1584/).
