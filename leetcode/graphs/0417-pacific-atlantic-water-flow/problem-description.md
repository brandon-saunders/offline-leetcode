# 417. Pacific Atlantic Water Flow

Medium

A rectangular island touches the Pacific Ocean along its **top and left** edges and the Atlantic Ocean along its **bottom and right** edges. `heights[r][c]` gives each cell's elevation.

Water can flow north, south, east, or west to a cell of **equal or lower** elevation. A cell on an ocean's edge can drain directly into that ocean.
Return all coordinates `[r,c]` from which water can reach **both** oceans. Coordinates may be returned in any order.

## Examples

### Example 1
**Input:** `heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]`

**Output:** `[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]`

One valid path to each ocean for every output cell is listed below. A boundary endpoint drains directly into the named ocean.

| Cell | Path to Pacific | Path to Atlantic |
| --- | --- | --- |
| `(0,4)` | `(0,4)` | `(0,4)` |
| `(1,3)` | `(1,3) → (0,3)` | `(1,3) → (1,4)` |
| `(1,4)` | `(1,4) → (1,3) → (0,3)` | `(1,4)` |
| `(2,2)` | `(2,2) → (1,2) → (0,2)` | `(2,2) → (2,3) → (2,4)` |
| `(3,0)` | `(3,0)` | `(3,0) → (4,0)` |
| `(3,1)` | `(3,1) → (3,0)` | `(3,1) → (4,1)` |
| `(4,0)` | `(4,0)` | `(4,0)` |

### Example 2
**Input:** `heights = [[1]]`

**Output:** `[[0,0]]`

**Explanation:** The single cell touches both oceans.

## Constraints

- `m == len(heights)` and `n == len(heights[r])`.
- `1 <= m, n <= 200`.
- `0 <= heights[r][c] <= 100000`.

---

Sources: [LeetCode](https://leetcode.com/problems/pacific-atlantic-water-flow/) · [public statement mirror](https://leetcode.doocs.org/en/lc/417/). Statement and examples verified against the pinned public mirror.
