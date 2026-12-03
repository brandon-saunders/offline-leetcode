# Solution: Valid Anagram

## Baseline
- Return `False` immediately if `s` and `t` have different lengths.
- Count the frequency of each character in `s` using a hash map.
- Iterate through `t` and decrement the corresponding character's count in the map.
- If any character in `t` has a remaining count of zero, return `False` right away.
- If all characters in `t` are matched without going negative, return `True`.

## Complexity
**Time**: O(n)
- Checking lengths takes O(1) time.
- Building the frequency map for `s` and consuming it with `t` each make one linear pass with O(1) average hash map operations.

```python
for char in s:                          # O(n)
    counts[char] = counts.get(char, 0) + 1
for char in t:                          # O(n)
    if counts.get(char, 0) == 0:
        return False
    counts[char] -= 1
```

**Space**: O(1)
- The hash map stores at most `k` distinct characters, which is bounded by 26 for lowercase English letters (O(1) auxiliary space).
- For general Unicode inputs, space is O(k), where `k` is the number of distinct characters in `s`.

```python
counts = {}  # At most 26 keys for lowercase English letters -> O(1)
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # Anagrams have identical sorted character sequences
        return sorted(s) == sorted(t)

# Time:  O(n log n) — sorting both strings of length n
# Space: O(n)       — storing the sorted character lists
```

</details>

<details>
<summary>Optimized: Frequency Hash Map</summary>

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # Count available occurrences of each character in s
        counts = {}
        for char in s:
            counts[char] = counts.get(char, 0) + 1

        # Consume one occurrence per character in t
        for char in t:
            if counts.get(char, 0) == 0:
                return False
            counts[char] -= 1

        return True

# Time:  O(n) — one pass over s and one pass over t
# Space: O(1) — at most 26 entries for lowercase English letters (O(k) for Unicode)
```

</details>
