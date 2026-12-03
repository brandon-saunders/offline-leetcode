# Solution: Detect Squares

## Baseline
- Store the multiplicity of every added coordinate `(x, y)` in a hash map `frequencies`.
- In `add(point)`, convert `point` to a tuple and increment its count in `frequencies` in O(1) time.
- In `count(point)`, iterate over every stored distinct point `(a, b)` as a candidate diagonal corner opposite `(x, y)`.
- A valid positive-area axis-aligned square exists if and only if `a != x` and `abs(a - x) == abs(b - y)`.
- Multiply the counts of `(a, b)`, `(a, y)`, and `(x, b)` and add the product to the total.

## Complexity
**Time**: O(1) for `add`, O(u) for `count`
- `add` performs a single hash-map lookup and increment in expected O(1) time.
- `count` scans all `u` distinct stored points once, doing O(1) arithmetic and two hash-map lookups per candidate diagonal.

```python
for (a, b), copies in self.frequencies.items():  # O(u) distinct points
    if a != x and abs(a - x) == abs(b - y):
        total += (copies * self.frequencies.get((a, y), 0)
                  * self.frequencies.get((x, b), 0))
```

**Space**: O(u)
- The `frequencies` dictionary stores one key-value pair per distinct added coordinate, where `u <= n` is the number of unique points.

```python
self.frequencies = {}  # O(u) entries for u distinct points
```

## Code
<details>
<summary>Brute Force</summary>

```python
class DetectSquares:
    def __init__(self):
        self.points = []

    def add(self, point: list[int]) -> None:
        # Store a copy of every added point
        self.points.append((point[0], point[1]))

    def count(self, point: list[int]) -> int:
        x, y = point
        total = 0

        # Try every stored point as the diagonal corner opposite (x, y)
        for a, b in self.points:
            if a != x and abs(a - x) == abs(b - y):
                # Count occurrences of the two required companion corners
                c1 = sum(1 for px, py in self.points if px == a and py == y)
                c2 = sum(1 for px, py in self.points if px == x and py == b)
                total += c1 * c2

        return total

# Time:  O(1) for add, O(n²) for count — scans all n points to count companions for each diagonal
# Space: O(n) — stores all n added points including duplicates
```

</details>

<details>
<summary>Optimized: Hash Map of Point Frequencies</summary>

```python
class DetectSquares:
    def __init__(self):
        self.frequencies = {}

    def add(self, point: list[int]) -> None:
        key = tuple(point)
        self.frequencies[key] = self.frequencies.get(key, 0) + 1

    def count(self, point: list[int]) -> int:
        x, y = point
        total = 0

        # Treat each distinct stored point (a, b) as the opposite diagonal corner
        for (a, b), copies in self.frequencies.items():
            if a != x and abs(a - x) == abs(b - y):
                # Multiply counts of the opposite corner and both companion corners
                total += (copies * self.frequencies.get((a, y), 0)
                          * self.frequencies.get((x, b), 0))

        return total

# Time:  O(1) for add, O(u) for count — iterates over u distinct stored points with O(1) lookups
# Space: O(u) — stores frequency counts for u distinct points
```

</details>
