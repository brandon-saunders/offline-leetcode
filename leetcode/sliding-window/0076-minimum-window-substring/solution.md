# Solution: Minimum Window Substring

## Baseline
- Initialize a `deficit` frequency map from `t` and set `missing = len(t)` to track how many required characters remain uncovered.
- Expand `right` across `s`, decrementing `missing` whenever `deficit[char] > 0` before decrementing `deficit[char]`.
- Once `missing == 0`, shrink `left` while the window remains valid, updating `(best_start, best_length)` whenever a shorter window is found.
- Increment `deficit[s[left]]` as `left` advances, and increment `missing` if that deficit becomes positive again.
- After scanning `s`, return `""` if no valid window was found, otherwise slice `s[best_start:best_start + best_length]` once.

## Complexity
**Time**: O(m + n)
- Let `m = len(s)` and `n = len(t)`; building `deficit` from `t` takes O(n) time.
- Both `left` and `right` only move forward across `s` at most `m` times each, performing O(1) map updates per step.

```python
for right, char in enumerate(s):  # right moves at most m steps
    ...
    while missing == 0:           # left moves at most m steps total across all iterations
        ...
        left += 1
```

**Space**: O(A)
- The `deficit` map stores counts for at most `A` distinct characters (at most 52 uppercase/lowercase ASCII letters, excluding the output slice).

```python
deficit = Counter(t)  # at most A distinct characters in s and t
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        target = Counter(t)
        best_start, best_length = 0, len(s) + 1

        # Try every starting index and expand until all characters of t are covered
        for i in range(len(s)):
            deficit = target.copy()
            missing = len(t)
            for j in range(i, len(s)):
                if deficit[s[j]] > 0:
                    missing -= 1
                deficit[s[j]] -= 1
                if missing == 0:
                    length = j - i + 1
                    if length < best_length:
                        best_start, best_length = i, length
                    break

        return "" if best_length > len(s) else s[best_start:best_start + best_length]

# Time:  O(m² + n) — up to m starting indices, each scanning up to m characters (m = len(s), n = len(t))
# Space: O(A)      — deficit counter holds at most A distinct characters (excluding output slice)
```

</details>

<details>
<summary>Optimized: Sliding Window with Deficit Map</summary>

```python
from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        deficit = Counter(t)  # positive = still needed, negative = surplus in window
        missing = len(t)
        left = 0
        best_start = 0
        best_length = len(s) + 1

        for right, char in enumerate(s):
            # Include s[right] in the window
            if deficit[char] > 0:
                missing -= 1
            deficit[char] -= 1

            # Shrink from the left while the window still covers all of t
            while missing == 0:
                length = right - left + 1
                if length < best_length:
                    best_start, best_length = left, length

                old = s[left]
                deficit[old] += 1
                if deficit[old] > 0:
                    missing += 1
                left += 1

        if best_length > len(s):
            return ""
        return s[best_start:best_start + best_length]

# Time:  O(m + n) — builds counter in O(n), and left/right pointers each move at most m steps
# Space: O(A)     — deficit map stores at most A distinct characters (excluding output slice)
```

</details>
