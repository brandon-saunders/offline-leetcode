# 39. Combination Sum

Medium

Return every distinct combination of values from `candidates` whose sum is `target`. The input values are distinct. A value may be selected as many times as needed.

Order within a combination does not distinguish it from another: two combinations differ only if some value has a different count. The result may be in any order. Each test input has fewer than 150 valid combinations.

### Example 1
**Input:** `candidates = [2,3,6,7], target = 7`  
**Output:** `[[2,2,3],[7]]`  
**Explanation:** Reusing 2 gives `2 + 2 + 3 = 7`; taking 7 alone also works.

### Example 2
**Input:** `candidates = [2,3,5], target = 8`  
**Output:** `[[2,2,2,2],[2,3,3],[3,5]]`

### Example 3
**Input:** `candidates = [2], target = 1`  
**Output:** `[]`

## Constraints

- `1 <= len(candidates) <= 30`.
- `2 <= candidates[i] <= 40`.
- All candidate values are distinct.
- `1 <= target <= 40`.
- The number of valid combinations is less than 150.

## Source

Statement and examples verified against [LeetCode](https://leetcode.com/problems/combination-sum/) via the [public statement mirror](https://leetcode.doocs.org/en/lc/39/).
