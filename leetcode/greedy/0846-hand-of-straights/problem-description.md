# 846. Hand of Straights

Medium

Rearrange all the cards in `hand` into groups. Every group must contain exactly `groupSize` cards whose values are consecutive integers, with one card of each value in that range. Cards with equal values are separate cards.

Return whether such a grouping is possible; every card must be used exactly once.

### Example 1

**Input:** `hand = [1,2,3,6,2,3,4,7,8], groupSize = 3`

**Output:** `true`

**Explanation:** One grouping is `[1,2,3]`, `[2,3,4]`, and `[6,7,8]`.

### Example 2

**Input:** `hand = [1,2,3,4,5], groupSize = 4`

**Output:** `false`

**Explanation:** Five cards cannot be divided into groups of four.

## Constraints

- `1 <= hand.length <= 10^4`
- `0 <= hand[i] <= 10^9`
- `1 <= groupSize <= hand.length`

Source: [LeetCode statement](https://leetcode.com/problems/hand-of-straights/); verified against the [pinned public mirror](https://leetcode.doocs.org/en/lc/846/).
