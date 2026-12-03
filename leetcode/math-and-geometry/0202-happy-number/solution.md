# Solution: Happy Number

## Baseline
- Define `step(v)` to return the sum of squares of the decimal digits of `v`.
- Repeatedly applying `step` either reaches `1` or enters a cycle in a small bounded state space.
- Use Floyd's cycle detection with a `slow` pointer starting at `n` and a `fast` pointer starting at `step(n)`.
- Advance `slow` by one step and `fast` by two steps until `fast == 1` or `slow == fast`.
- Return `fast == 1` to indicate whether the sequence reached `1` rather than a non-one cycle.

## Complexity
**Time**: O(log n)
- Extracting digits of `n` in the first transition takes O(log n) time (proportional to the number of decimal digits).
- Every subsequent value is bounded by a small constant (at most `243` after at most two steps for 32-bit integers), so cycle detection takes O(1) additional steps.

```python
def step(value: int) -> int:
    total = 0
    while value:                        # O(log value) digit extractions
        value, digit = divmod(value, 10)
        total += digit * digit
    return total
```

**Space**: O(1)
- Floyd's cycle detection tracks only two integer pointers (`slow` and `fast`) with no hash set.

## Code
<details>
<summary>Optimized: Hash Set</summary>

```python
class Solution:
    def isHappy(self, n: int) -> bool:
        def step(value: int) -> int:
            total = 0
            while value:
                value, digit = divmod(value, 10)
                total += digit * digit
            return total

        seen = set()
        # Repeat until reaching 1 or detecting a repeated state
        while n != 1 and n not in seen:
            seen.add(n)
            n = step(n)

        return n == 1

# Time:  O(log n) — O(log n) for the initial digit sum, then bounded transitions
# Space: O(log n) — stores visited values in a hash set (bounded by O(1) for fixed-width ints)
```

</details>

<details>
<summary>Optimized: Fast and Slow Pointers</summary>

```python
class Solution:
    def isHappy(self, n: int) -> bool:
        def step(value: int) -> int:
            total = 0
            while value:
                value, digit = divmod(value, 10)
                total += digit * digit
            return total

        slow, fast = n, step(n)
        # Advance slow by 1 step and fast by 2 steps until they meet or reach 1
        while fast != 1 and slow != fast:
            slow = step(slow)
            fast = step(step(fast))

        return fast == 1

# Time:  O(log n) — O(log n) for the first digit extraction, then O(1) steps to meet or hit 1
# Space: O(1)     — only two integer pointers are maintained
```

</details>
