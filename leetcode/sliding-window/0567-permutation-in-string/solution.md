# Solution: Permutation in String

## Baseline
- A substring of `s2` is a permutation of `s1` if and only if it has length `len(s1)` and identical character frequencies.
- Count `s1` into a 26-entry frequency array `target` and maintain a second 26-entry array `window` for a fixed-size sliding window of length `len(s1)` over `s2`.
- At each index `right`, increment the incoming character's count and, once `right >= len(s1)`, decrement the departing character at `right - len(s1)`.
- Return `True` immediately as soon as a full window satisfies `window == target`, or `False` if the scan finishes with no match.

## Complexity
**Time**: O(n + m)
- Counting `s1` of length `m` takes O(m) time.
- Sliding over `s2` of length `n` performs O(1) array updates and compares two 26-element arrays (`O(26) = O(1)`) per step, giving O(n + m) total time.

```python
for right, char in enumerate(s2):                     # O(n) iterations
    window[ord(char) - ord("a")] += 1                 # O(1)
    if right >= size:
        window[ord(s2[right - size]) - ord("a")] -= 1 # O(1)
    if right >= size - 1 and window == target:        # O(26) = O(1)
        return True
```

**Space**: O(1)
- Only two fixed 26-element arrays (`target` and `window`) are allocated.

```python
target = [0] * 26
window = [0] * 26  # O(1) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        sorted_s1 = sorted(s1)

        # Sort every substring of s2 of length len(s1) and compare with sorted s1
        for i in range(len(s2) - size + 1):
            if sorted(s2[i:i + size]) == sorted_s1:
                return True

        return False

# Time:  O(n * m log m) — sorts up to n - m + 1 substrings of length m
# Space: O(m)           — stores sorted substrings of length m
```

</details>

<details>
<summary>Optimized: Fixed-Size Sliding Window</summary>

```python
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        if size > len(s2):
            return False

        target = [0] * 26
        window = [0] * 26
        for char in s1:
            target[ord(char) - ord("a")] += 1

        for right, char in enumerate(s2):
            # Add the entering character
            window[ord(char) - ord("a")] += 1
            # Remove the character that fell outside the window of length size
            if right >= size:
                window[ord(s2[right - size]) - ord("a")] -= 1
            # Full window matches s1's frequencies -> permutation found
            if right >= size - 1 and window == target:
                return True

        return False

# Time:  O(n + m) — builds target in O(m) and slides across s2 in O(26 * n) = O(n)
# Space: O(1)     — two fixed 26-element frequency arrays
```

</details>
