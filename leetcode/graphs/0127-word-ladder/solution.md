# Solution: Word Ladder

## Baseline
- Model words as graph vertices with edges between words differing by exactly one letter, turning the problem into an unweighted shortest-path search.
- Put `wordList` into a hash set `remaining` for O(1) membership checks and return `0` immediately if `endWord` is absent.
- Run Breadth-First Search (BFS) from `(beginWord, 1)` using a queue, removing `beginWord` from `remaining` if present.
- For each dequeued word, try replacing each character position with all 25 other lowercase letters; whenever a candidate is in `remaining`, remove it immediately and enqueue `(candidate, length + 1)`.
- Return `length + 1` as soon as `endWord` is generated, or `0` if the queue empties without reaching it.

## Complexity
**Time**: O(N · L²)
- Each of the `N` dictionary words (plus `beginWord`) is dequeued and expanded at most once because words are removed from `remaining` upon discovery.
- For each word of length `L`, trying `26` letters at each of `L` positions creates `26 * L` candidate strings, and string slicing/hashing each candidate takes O(L) time.
- Multiplying `O(N)` words by `O(26 * L²)` work per word yields O(N · L²) total time.

```python
while queue:                                        # O(N) words popped at most once
    word, length = queue.popleft()
    for i in range(len(word)):                      # O(L) positions
        for ch in alphabet:                         # 26 letters
            candidate = word[:i] + ch + word[i+1:]  # O(L) string build + hash lookup
```

**Space**: O(N · L)
- The `remaining` set holds up to `N` words of length `L`, using O(N · L) space.
- The BFS queue holds at most `N` words of length `L` at any time, also O(N · L).

```python
remaining = set(wordList)           # O(N * L) unvisited words
queue = deque([(beginWord, 1)])     # O(N * L) worst-case frontier
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList:
            return 0

        def differs_by_one(a: str, b: str) -> bool:
            return sum(c1 != c2 for c1, c2 in zip(a, b)) == 1

        remaining = set(wordList)
        remaining.discard(beginWord)
        queue = deque([(beginWord, 1)])

        while queue:
            word, length = queue.popleft()
            # Scan all remaining words to find one-letter neighbors
            next_words = [w for w in remaining if differs_by_one(word, w)]
            for candidate in next_words:
                if candidate == endWord:
                    return length + 1
                remaining.remove(candidate)
                queue.append((candidate, length + 1))

        return 0

# Time:  O(N² · L) — compares each popped word against up to N remaining words of length L
# Space: O(N · L)  — stores the unvisited set and BFS queue
```

</details>

<details>
<summary>Optimized: BFS with Character Substitution</summary>

```python
from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        remaining = set(wordList)
        if endWord not in remaining:
            return 0

        remaining.discard(beginWord)
        queue = deque([(beginWord, 1)])
        alphabet = "abcdefghijklmnopqrstuvwxyz"

        while queue:
            word, length = queue.popleft()
            for i, old_char in enumerate(word):
                for letter in alphabet:
                    if letter == old_char:
                        continue
                    candidate = word[:i] + letter + word[i + 1:]
                    if candidate not in remaining:
                        continue
                    if candidate == endWord:
                        return length + 1
                    # Mark visited on discovery to prevent duplicate enqueues
                    remaining.remove(candidate)
                    queue.append((candidate, length + 1))

        return 0

# Time:  O(N · L²) — at most N words expanded, each generating 25 * L candidates of length L
# Space: O(N · L)  — stores the remaining word set and BFS queue
```

</details>

## Bonus
### Bidirectional BFS
- Search simultaneously from both `beginWord` (`front`) and `endWord` (`back`), stopping as soon as a generated neighbor appears in the opposite frontier.
- At each level, swap `front` and `back` if needed so the smaller frontier is always expanded first, keeping the branching factor minimal.
- Meeting in the middle cuts the effective search depth in half, shrinking explored states from O(bᵈ) to O(b^(d/2)) in practice.

**Time**: O(N · L²) — worst-case bound matches standard BFS, while meeting in the middle dramatically reduces explored states in practice
**Space**: O(N · L) — stores remaining words and both active frontiers

<details>
<summary>Bidirectional BFS</summary>

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        remaining = set(wordList)
        if endWord not in remaining:
            return 0

        front = {beginWord}
        back = {endWord}
        remaining.discard(beginWord)
        remaining.discard(endWord)
        length = 1
        alphabet = "abcdefghijklmnopqrstuvwxyz"

        while front and back:
            # Always expand the smaller frontier to minimize branching
            if len(front) > len(back):
                front, back = back, front

            next_front = set()
            for word in front:
                for i, old_char in enumerate(word):
                    for letter in alphabet:
                        if letter == old_char:
                            continue
                        candidate = word[:i] + letter + word[i + 1:]
                        # Frontiers meet: shortest path found
                        if candidate in back:
                            return length + 1
                        if candidate in remaining:
                            remaining.remove(candidate)
                            next_front.add(candidate)

            front = next_front
            length += 1

        return 0

# Time:  O(N · L²) worst case — dramatically reduces explored states in practice by meeting in the middle
# Space: O(N · L)  — stores remaining words and both active frontiers
```

</details>
