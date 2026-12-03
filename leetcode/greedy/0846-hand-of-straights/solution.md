# Solution: Hand of Straights

## Baseline
- Return `False` immediately if `len(hand)` is not divisible by `groupSize`.
- Count the frequency of every card value in a `Counter`.
- Iterate over `hand` in sorted order; whenever a card still has a positive count, it is the smallest remaining card and must start a consecutive group.
- Decrement the count of each value from `value` through `value + groupSize - 1`, returning `False` if any required value is missing.
- Return `True` once all cards are successfully grouped.

## Complexity
**Time**: O(n log n)
- Sorting `n` cards takes O(n log n) time.
- Each successful inner loop iteration decrements a card's count permanently (at most `n` total decrements), and a failing iteration exits within `groupSize <= n` steps, so the grouping pass is O(n).

```python
for value in sorted(hand):                   # O(n log n) sort
    if remaining[value] == 0:
        continue
    for needed in range(value, value + groupSize):  # O(n) total decrements across all groups
        remaining[needed] -= 1
```

**Space**: O(n)
- The frequency `Counter` and the sorted copy of `hand` each take up to O(n) space.

```python
remaining = Counter(hand)  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False

        cards = sorted(hand)
        used = [False] * n

        for i in range(n):
            if used[i]:
                continue
            # Start a new group at the smallest unused card
            start = cards[i]
            used[i] = True
            needed = start + 1
            count = 1
            j = i + 1
            # Linearly scan forward for the remaining consecutive values
            while count < groupSize and j < n:
                if not used[j] and cards[j] == needed:
                    used[j] = True
                    needed += 1
                    count += 1
                j += 1
            if count < groupSize:
                return False

        return True

# Time:  O(n²) — up to n / groupSize groups, each scanning up to n cards
# Space: O(n)  — stores the sorted copy and used boolean array
```

</details>

<details>
<summary>Optimized: Frequency Map + Sorting</summary>

```python
from collections import Counter


class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        remaining = Counter(hand)

        for value in sorted(hand):
            if remaining[value] == 0:
                continue
            # Smallest unused card must start a consecutive group of length groupSize
            for needed in range(value, value + groupSize):
                if remaining[needed] == 0:
                    return False
                remaining[needed] -= 1

        return True

# Time:  O(n log n) — dominated by sorting; each card is decremented once in O(n) total
# Space: O(n)       — stores the frequency map and sorted copy of hand
```

</details>

## Bonus
### Linear-Time Start Finding
- Count card frequencies in a `Counter` and avoid sorting by finding the start of each consecutive run on the fly.
- For each unused `card`, walk backward while `remaining[start - 1] > 0` to locate the smallest available card in its consecutive run.
- Greedily form and decrement all groups starting from `start` up through `card`, returning `False` immediately if any required card is missing.

**Time**: O(n) — each card is visited a constant number of times when walking back and decrementing
**Space**: O(n) — stores the frequency counter

<details>
<summary>Linear-Time Start Finding</summary>

```python
from collections import Counter


class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        remaining = Counter(hand)

        for card in hand:
            if remaining[card] == 0:
                continue
            # Walk backward to find the smallest available card in this consecutive run
            start = card
            while remaining[start - 1] > 0:
                start -= 1

            # Greedily consume all groups starting from start up through card
            while start <= card:
                while remaining[start] > 0:
                    for needed in range(start, start + groupSize):
                        if remaining[needed] == 0:
                            return False
                        remaining[needed] -= 1
                start += 1

        return True

# Time:  O(n) — each card is visited a constant number of times when walking back and decrementing
# Space: O(n) — stores the frequency counter
```

</details>
