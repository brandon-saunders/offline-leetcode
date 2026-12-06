from collections import deque
from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("a", "b", "expected"), [
    param("horse", "ros", 3, id="example-1"),
    param("intention", "execution", 5, id="example-2"),
    param("", "", 0, id="both-empty", marks=hint("Nothing to change.")),
    param("", "abc", 3, id="insert-all", marks=hint("Three inserts. dp[0][j] = j.")),
    param("abc", "", 3, id="delete-all", marks=hint("Three deletes. dp[i][0] = i.")),
    param("a", "b", 1, id="one-replace", marks=hint("One replace, not a delete plus an insert.")),
    param("ab", "ba", 2, id="swap", marks=hint("There is no swap operation; two replaces.")),
    param("ab", "acb", 1, id="one-insert", marks=hint("Insert 'c' in the middle.")),
    param("kitten", "sitting", 3, id="kitten-sitting", marks=hint("Replace k, replace e, insert g.")),
    param("abc", "abc", 0, id="identical", marks=hint("Equal strings need 0 edits.")),
    param("a" * 500, "b" * 500, 500, id="max-all-replace", marks=hint("500 replaces. O(m * n) is 250,000 cells and passes.")),
    param("", "a" * 500, 500, id="max-insert", marks=hint("500 inserts into an empty string.")),
    param("a" * 499 + "b", "b" + "a" * 499, 2, id="shift-by-one",
          marks=hint("Insert 'b' at the front and delete the last 'b' (or replace both ends): 2 edits.")),
])
def test_examples_and_boundaries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus empty strings, swaps, inserts, and
    500-character strings.

    - The base row and column are dp[i][0] = i and dp[0][j] = j. Starting them at 0 fails the empty-string cases.
    - When a[i - 1] == b[j - 1], take dp[i - 1][j - 1] with no +1. Otherwise 1 + min(delete, insert, replace).
    - Recursion without memo is exponential at length 500; the table is O(m * n).
    """
    assert Solution().minDistance(a, b) == expected


def edit_graph_distances(start, max_length):
    # An unweighted graph of actual strings, not a prefix recurrence.
    distances = {start: 0}
    queue = deque([start])
    while queue:
        word = queue.popleft()
        neighbors = set()
        for i in range(len(word)):
            neighbors.add(word[:i] + word[i + 1:])
            for char in "ab":
                neighbors.add(word[:i] + char + word[i + 1:])
        if len(word) < max_length:
            for i in range(len(word) + 1):
                for char in "ab":
                    neighbors.add(word[:i] + char + word[i:])
        for neighbor in neighbors:
            if neighbor not in distances:
                distances[neighbor] = distances[word] + 1
                queue.append(neighbor)
    return distances


def test_small_strings_by_shortest_edit_paths():
    """Brute-force check: every pair of strings of length 0-3 over 'ab', compared against a breadth-first
    search over single-character inserts, deletes, and replaces. The Message line shows (a, b).

    - A result too high usually means replace is missing from the min, or a match still adds 1.
    - Check the index shift: dp[i][j] compares a[i - 1] with b[j - 1].
    - With rolling rows, save the old diagonal before overwriting it.
    """
    words = ["".join(x) for n in range(4) for x in product("ab", repeat=n)]
    solver = Solution()
    for a in words:
        distances = edit_graph_distances(a, 3)
        for b in words:
            assert solver.minDistance(a, b) == distances[b], (a, b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
