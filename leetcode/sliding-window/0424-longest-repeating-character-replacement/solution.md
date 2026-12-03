# Solution: Longest Repeating Character Replacement

## Baseline
- A window of length `L` can be turned into a single repeated character using at most `k` replacements if and only if `L - max_freq <= k`.
- Maintain a sliding window `[left, right]` with a frequency table `counts` and the highest single-character frequency seen in any window so far (`max_freq`).
- At each `right`, increment `counts[s[right]]` and update `max_freq = max(max_freq, counts[s[right]])`.
- If `(right - left + 1) - max_freq > k`, decrement `counts[s[left]]` and advance `left` by `1` so the window never shrinks below the best length found so far.
- Return `len(s) - left` (or the tracked maximum window length) once the scan finishes.

## Complexity
**Time**: O(n)
- The `right` pointer scans all `n` characters once, and `left` advances at most once per iteration.
- Updating `counts` and `max_freq` takes O(1) time per step without rescanning all 26 letters.

```python
for right, char in enumerate(s):           # O(n) iterations
    counts[char] = counts.get(char, 0) + 1
    max_freq = max(max_freq, counts[char]) # O(1)
    if right - left + 1 - max_freq > k:    # O(1) shrink
        counts[s[left]] -= 1
        left += 1
```

**Space**: O(1)
- The string contains only uppercase English letters, so `counts` stores at most 26 entries (`O(26) = O(1)`).

```python
counts = {}  # at most 26 uppercase English letters -> O(1)
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        best = 0

        # Check every substring by tracking character frequencies as end expands
        for start in range(n):
            counts = {}
            max_freq = 0
            for end in range(start, n):
                char = s[end]
                counts[char] = counts.get(char, 0) + 1
                max_freq = max(max_freq, counts[char])
                if end - start + 1 - max_freq <= k:
                    best = max(best, end - start + 1)
                else:
                    break  # Extending further cannot reduce required replacements

        return best

# Time:  O(n²) — up to n(n + 1)/2 substrings checked
# Space: O(1)  — frequency map holds at most 26 uppercase letters
```

</details>

<details>
<summary>Optimized: Sliding Window</summary>

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = max_freq = best = 0

        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1
            # Track the highest frequency seen; only a larger max_freq can beat best
            max_freq = max(max_freq, counts[char])
            # Slide left by 1 if replacements needed exceed k
            if right - left + 1 - max_freq > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)

        return best

# Time:  O(n) — single pass with O(1) work per character
# Space: O(1) — frequency map holds at most 26 uppercase letters
```

</details>
