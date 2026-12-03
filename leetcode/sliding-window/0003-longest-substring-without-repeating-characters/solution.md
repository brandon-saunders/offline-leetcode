# Solution: Longest Substring Without Repeating Characters

## Baseline
- Maintain a sliding window `[left, right]` that always contains unique characters, along with a hash map `last` storing each character's most recent index.
- Iterate `right` across `s` from left to right.
- When `s[right]` has been seen before, advance `left = max(left, last.get(char, -1) + 1)` so `left` never moves backward.
- Update `last[char] = right` and record the maximum window length `right - left + 1`.
- Return the maximum length seen after one pass.

## Complexity
**Time**: O(n)
- The `right` pointer visits each of the `n = len(s)` characters exactly once.
- Each iteration performs O(1) expected hash-map lookup, update, and maximum calculations.

```python
for right, char in enumerate(s):                  # O(n) single pass
    left = max(left, last.get(char, -1) + 1)      # O(1) lookup
    last[char] = right
    best = max(best, right - left + 1)
```

**Space**: O(min(n, A))
- The `last` dictionary stores at most one entry per distinct character in `s`, bounded by both `n` and the alphabet size `A`.

```python
last = {}  # at most min(n, A) distinct characters
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        best = 0

        # Try every starting index and expand until a duplicate character appears
        for i in range(n):
            seen = set()
            for j in range(i, n):
                if s[j] in seen:
                    break
                seen.add(s[j])
                best = max(best, j - i + 1)

        return best

# Time:  O(n²)        — nested loops check up to O(n²) substrings
# Space: O(min(n, A)) — set holds at most min(n, A) distinct characters
```

</details>

<details>
<summary>Optimized: Sliding Window with Hash Map</summary>

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}  # char -> most recent index seen
        left = best = 0

        for right, char in enumerate(s):
            # Move left past the previous occurrence if it lies inside the current window
            left = max(left, last.get(char, -1) + 1)
            last[char] = right
            best = max(best, right - left + 1)

        return best

# Time:  O(n)         — each character is visited once with O(1) hash-map operations
# Space: O(min(n, A)) — hash map stores the latest index for each distinct character
```

</details>
