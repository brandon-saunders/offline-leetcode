# 2013. Detect Squares

Medium

Design `DetectSquares` for a stream of integer-coordinate points:

- `DetectSquares()` creates an empty structure.
- `add(point)` stores one occurrence of `[x,y]`. Repeated coordinates are allowed and count as distinct stored points. Return nothing.
- `count(point)` returns how many ways to choose three stored point occurrences which, together with the query point, form an axis-aligned square of positive area.

Axis-aligned means all edges are parallel to the coordinate axes and all four side lengths are equal. The query is an additional corner; it need not have been added. Counting does not add it.

## Example 1

**Input:** `operations = ["DetectSquares","add","add","add","count","count","add","count"], arguments = [[],[[3,10]],[[11,2]],[[3,2]],[[11,10]],[[14,8]],[[11,2]],[[11,10]]]`

**Output:** `[null,null,null,null,1,0,null,2]`

**Explanation:** The first three added points complete one square with query `[11,10]`. Query `[14,8]` has no square. Adding a second occurrence of `[11,2]` gives two choices for that corner, so the final count is two.

## Constraints

- Each point has exactly two coordinates.
- `0 <= x, y <= 1000`.
- There are at most 3000 calls to `add` and `count` in total.

Source: [LeetCode](https://leetcode.com/problems/detect-squares/); [public statement mirror](https://leetcode.doocs.org/en/lc/2013/). Examples and bounds checked against the pinned public statement.
