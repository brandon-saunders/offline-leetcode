# Solution: Car Fleet

## Baseline
- Pair each car's `(position, speed)` and sort them in descending order of position so cars closest to `target` are processed first.
- A car's unobstructed arrival time is `(target - position) / speed`, which can be compared exactly using integer cross-multiplication.
- Track the arrival time of the slowest (rear-most) fleet formed ahead of the current car.
- If the current car's arrival time is strictly greater than that fleet's time, it cannot catch up and starts a new fleet; otherwise it merges into the fleet ahead.
- Return the total number of fleets created after scanning all cars.

## Complexity
**Time**: O(n log n)
- Sorting the `n` `(position, speed)` pairs by decreasing position takes O(n log n) time.
- The single linear pass over the sorted cars performs O(1) work per car, which is dominated by the sort.

```python
for place, velocity in sorted(zip(position, speed), reverse=True):  # O(n log n) sort
    distance = target - place
    if distance * last_speed > last_distance * velocity:            # O(1) per car
        fleets += 1
        last_distance, last_speed = distance, velocity
```

**Space**: O(n)
- Sorting the zipped `(position, speed)` pairs allocates an O(n) list.
- The greedy scan itself uses only O(1) extra variables (`fleets`, `last_distance`, `last_speed`).

```python
sorted(zip(position, speed), reverse=True)  # O(n) space for sorted pairs
```

## Code
<details>
<summary>Optimized: Sort + Monotonic Stack</summary>

```python
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Process cars from closest to target to farthest
        cars = sorted(zip(position, speed), reverse=True)
        fleet_times = []

        for place, velocity in cars:
            arrival_time = (target - place) / velocity
            # A car starts a new fleet only if it arrives strictly later than the fleet ahead
            if not fleet_times or arrival_time > fleet_times[-1]:
                fleet_times.append(arrival_time)

        return len(fleet_times)

# Time:  O(n log n) — dominated by sorting the n cars by position
# Space: O(n)       — stores the sorted car pairs and fleet arrival times stack
```

</details>

<details>
<summary>Optimized: Sort + Greedy Scan</summary>

```python
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleets = 0
        # Track the arrival time of the latest fleet as a fraction (last_distance / last_speed)
        last_distance, last_speed = 0, 1

        for place, velocity in sorted(zip(position, speed), reverse=True):
            distance = target - place
            # Compare distance / velocity > last_distance / last_speed without floating-point error
            if distance * last_speed > last_distance * velocity:
                fleets += 1
                last_distance, last_speed = distance, velocity

        return fleets

# Time:  O(n log n) — dominated by sorting the n cars by decreasing position
# Space: O(n)       — O(n) for the sorted pairs list; O(1) for the scan state
```

</details>
