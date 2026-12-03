# Solution: Group Anagrams

## Baseline
- Two strings are anagrams if and only if they have the exact same frequency for every lowercase English letter.
- For each string in `strs`, count its characters into a 26-element array.
- Convert the count array to a hashable `tuple` and use it as a key in a hash map.
- Append the original string to the list associated with that key.
- Return all grouped lists from the hash map values.

## Complexity
**Time**: O(n · k)
- Let `n` be the number of strings and `k` be the maximum length of a string.
- Counting characters for each string takes O(k) time, and building/hashing its 26-element tuple takes O(26) = O(1) time.
- Processing all `n` strings therefore takes O(n · k) total time.

```python
for word in strs:                         # O(n) strings
    counts = [0] * 26                     # O(1) fixed alphabet size
    for char in word:                     # O(k) characters per string
        counts[ord(char) - ord("a")] += 1
    groups[tuple(counts)].append(word)    # O(1) tuple creation and hash
```

**Space**: O(n)
- Excluding the returned output lists, the hash map stores at most `n` distinct 26-element count tuples, using O(26n) = O(n) auxiliary space.
- Including the output groups that reference all input strings takes O(n · k) total space.

```python
groups = defaultdict(list)  # at most n keys of size 26 -> O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)
        visited = [False] * n
        result = []

        # Compare each ungrouped string against all remaining strings
        for i in range(n):
            if visited[i]:
                continue
            visited[i] = True
            group = [strs[i]]
            sig_i = sorted(strs[i])

            for j in range(i + 1, n):
                if not visited[j] and len(strs[i]) == len(strs[j]) and sorted(strs[j]) == sig_i:
                    visited[j] = True
                    group.append(strs[j])

            result.append(group)

        return result

# Time:  O(n² · k log k) — up to O(n²) pairs, each compared via sorting in O(k log k)
# Space: O(n + k)        — visited array plus temporary sorted character lists (excluding output)
```

</details>

<details>
<summary>Optimized: Sorted String Key</summary>

```python
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        # Sorting each string produces an identical canonical key for all anagrams
        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)

        return list(groups.values())

# Time:  O(n · k log k) — sorts each of the n strings of length up to k
# Space: O(n · k)       — stores sorted string keys of total length up to n · k (excluding output)
```

</details>

<details>
<summary>Optimized: Character Count Key</summary>

```python
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for word in strs:
            # Build a 26-letter frequency signature for the current word
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord("a")] += 1
            groups[tuple(counts)].append(word)

        return list(groups.values())

# Time:  O(n · k) — counts characters across n strings of length up to k with O(26) key hashing
# Space: O(n)     — stores at most n fixed-size 26-element tuple keys (excluding output)
```

</details>
