# 875. Koko Eating Bananas

Medium

Koko has `piles[i]` bananas in each pile and must finish all piles within `h` hours. She chooses a positive integer eating speed `k`.

During an hour she chooses one pile and eats up to `k` bananas from it. If that pile has fewer than `k` bananas remaining, she finishes it and does not start another pile until the next hour.

Return the minimum speed that finishes all bananas within the deadline.

## Examples

### Example 1
**Input:** `piles = [3,6,7,11], h = 8`  
**Output:** `4`  
At speed 4, the piles require 1, 2, 2, and 3 hours, totaling 8.

### Example 2
**Input:** `piles = [30,11,23,4,20], h = 5`  
**Output:** `30`  
Each pile must take exactly one hour.

### Example 3
**Input:** `piles = [30,11,23,4,20], h = 6`  
**Output:** `23`  
The first pile takes two hours and each other pile takes one.

## Constraints

- `1 <= len(piles) <= 10^4`.
- `len(piles) <= h <= 10^9`.
- `1 <= piles[i] <= 10^9`.

Source: [LeetCode](https://leetcode.com/problems/koko-eating-bananas/) · [public statement mirror](https://leetcode.doocs.org/en/lc/875/).
