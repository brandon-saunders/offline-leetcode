# Solution: Merge Triplets to Form Target Triplet

## Baseline
- Taking the coordinate-wise maximum can never decrease a value, so any triplet with a coordinate greater than `target` can never be used.
- Iterate through `triplets` and skip any triplet where at least one coordinate exceeds the corresponding coordinate in `target`.
- For every eligible triplet, update a running coordinate-wise maximum `best` (initialized to `[0, 0, 0]`).
- Return `True` if `best == target` after checking all triplets, otherwise `False`.

## Complexity
**Time**: O(n)
- Each of the `n` triplets is inspected once with constant O(1) work across its 3 coordinates.

```python
for triplet in triplets:  # O(n) triplets, 3 coordinates each -> O(n)
    if all(triplet[i] <= target[i] for i in range(3)):
        for i in range(3):
            best[i] = max(best[i], triplet[i])
```

**Space**: O(1)
- Only a fixed-size list `best` of 3 integers is maintained.

## Code
<details>
<summary>Optimized: Greedy Single Pass</summary>

```python
class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        best = [0, 0, 0]

        for triplet in triplets:
            # Skip any triplet that exceeds target in any coordinate
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                continue
            # Merge all eligible triplets via coordinate-wise maximum
            for i in range(3):
                best[i] = max(best[i], triplet[i])

        return best == target

# Time:  O(n) — single pass over n triplets, checking 3 coordinates per triplet
# Space: O(1) — only tracks a 3-element array for the merged maximum
```

</details>
