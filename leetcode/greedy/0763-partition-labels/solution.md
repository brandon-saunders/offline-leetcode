# Solution: Partition Labels

## Baseline
- Record the last index of every character in `s` using a hash map `last`.
- Sweep through `s` with pointers `start` and `end`, extending `end = max(end, last[char])` at each character.
- Whenever the current index `i` reaches `end`, every character seen in the current partition has appeared for the last time.
- Append `i - start + 1` to the result list and reset `start = i + 1` to begin the next partition.

## Complexity
**Time**: O(n)
- Building the `last` occurrence map takes one O(n) pass over `s`.
- Sweeping through `s` to cut partitions takes a second O(n) pass with O(1) work per character.

```python
last = {char: i for i, char in enumerate(s)}  # O(n) first pass
for i, char in enumerate(s):                  # O(n) second pass
    end = max(end, last[char])
```

**Space**: O(1)
- The `last` dictionary stores at most 26 entries for lowercase English letters, which is O(1) auxiliary space (excluding the output list).

```python
last = {char: i for i, char in enumerate(s)}  # at most 26 keys -> O(1)
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        n = len(s)
        lengths = []
        start = 0

        while start < n:
            end = start
            i = start
            # Expand end by scanning from the right for each character's last occurrence
            while i <= end:
                last_pos = s.rfind(s[i])
                if last_pos > end:
                    end = last_pos
                i += 1
            lengths.append(end - start + 1)
            start = end + 1

        return lengths

# Time:  O(n²) — each of the n characters triggers an O(n) rightmost search
# Space: O(1)  — uses only index pointers (excluding output list)
```

</details>

<details>
<summary>Optimized: Last-Occurrence Greedy</summary>

```python
class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        # Precompute the final index of each character
        last = {char: i for i, char in enumerate(s)}
        lengths = []
        start = 0
        end = 0

        for i, char in enumerate(s):
            end = max(end, last[char])
            # All characters in [start, i] end on or before i, so close the partition
            if i == end:
                lengths.append(i - start + 1)
                start = i + 1

        return lengths

# Time:  O(n) — two linear passes over s
# Space: O(1) — hash map holds at most 26 lowercase letters (excluding output list)
```

</details>
