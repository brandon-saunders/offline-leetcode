# Solution: Gas Station

## Baseline
- Track both the overall net fuel (`total`) and the current candidate's running fuel (`tank`) in a single pass.
- At each station `i`, add `gas[i] - cost[i]` to both `total` and `tank`.
- Whenever `tank` drops below zero, no station from `start` through `i` can complete the circuit, so reset `start = i + 1` and `tank = 0`.
- After scanning all stations, return `start` if `total >= 0`, otherwise return `-1`.

## Complexity
**Time**: O(n)
- The algorithm makes a single linear pass over the `n` stations.
- Each iteration performs only constant-time arithmetic and a single comparison.

```python
for i in range(len(gas)):           # O(n) iterations
    change = gas[i] - cost[i]       # O(1) per station
    total += change
    tank += change
```

**Space**: O(1)
- Only three integer variables (`start`, `tank`, `total`) are maintained across the loop.

```python
start = tank = total = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)

        # Try starting the circuit from every station
        for start in range(n):
            tank = 0
            completed = True
            for step in range(n):
                idx = (start + step) % n
                tank += gas[idx] - cost[idx]
                if tank < 0:
                    completed = False
                    break
            if completed:
                return start

        return -1

# Time:  O(n²) — tests up to n starting stations, each simulating up to n legs
# Space: O(1)  — uses only loop and tank variables
```

</details>

<details>
<summary>Optimized: Greedy Single Pass</summary>

```python
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        start = 0
        tank = 0
        total = 0

        for i in range(len(gas)):
            change = gas[i] - cost[i]
            total += change
            tank += change
            # If tank < 0, no station in [start, i] can be a valid start
            if tank < 0:
                start = i + 1
                tank = 0

        # A valid circuit exists iff total gas covers total cost
        return start if total >= 0 else -1

# Time:  O(n) — single pass over all stations with O(1) work per station
# Space: O(1) — tracks only start, tank, and total counters
```

</details>
