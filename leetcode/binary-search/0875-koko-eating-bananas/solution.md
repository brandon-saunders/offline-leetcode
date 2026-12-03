# Solution: Koko Eating Bananas

## Baseline
- Binary-search the eating speed `k` over `[1, max(piles)]`, since speed `max(piles)` always finishes in `len(piles) <= h` hours.
- At a candidate speed `speed`, a pile of size `pile` takes `ceil(pile / speed) = (pile + speed - 1) // speed` hours.
- Sum these per-pile hours to check if Koko finishes within `h` hours.
- Because required hours monotonically decrease as speed increases, set `high = speed` when feasible and `low = speed + 1` otherwise.
- Return `low` once `low == high`, which is the minimum feasible eating speed.

## Complexity
**Time**: O(n log M)
- Let `n = len(piles)` and `M = max(piles)`.
- Binary search over `[1, M]` executes O(log M) iterations.
- Each iteration computes the total hours across all `n` piles in O(n) time, giving O(n log M) total time.

```python
while low < high:                                              # O(log M) iterations
    speed = (low + high) // 2
    hours = sum((pile + speed - 1) // speed for pile in piles) # O(n) check
```

**Space**: O(1)
- Only scalar integer variables (`low`, `high`, `speed`, `hours`) are used.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # Try every eating speed from 1 up to max(piles)
        for speed in range(1, max(piles) + 1):
            hours = sum((pile + speed - 1) // speed for pile in piles)
            if hours <= h:
                return speed

        return max(piles)

# Time:  O(n · M) — tests up to M = max(piles) speeds, scanning all n piles each time
# Space: O(1)     — uses only constant integer variables
```

</details>

<details>
<summary>Optimized: Binary Search on Answer</summary>

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low, high = 1, max(piles)

        while low < high:
            speed = (low + high) // 2
            # Compute total hours needed using integer ceiling division
            hours = sum((pile + speed - 1) // speed for pile in piles)
            # Keep speed if feasible; otherwise search strictly faster speeds
            if hours <= h:
                high = speed
            else:
                low = speed + 1

        return low

# Time:  O(n log M) — O(log M) binary-search probes where M = max(piles), each O(n)
# Space: O(1)       — uses only constant integer state
```

</details>
