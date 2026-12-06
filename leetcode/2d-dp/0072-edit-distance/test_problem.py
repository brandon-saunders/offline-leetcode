from collections import deque
from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("a", "b", "expected"), [
    param("horse", "ros", 3, id="example-1"),
    param("intention", "execution", 5, id="example-2"),
    param("", "", 0, id="both-empty"),
    param("", "abc", 3, id="insert-all"),
    param("abc", "", 3, id="delete-all"),
    param("a", "b", 1, id="one-replace"),
    param("ab", "ba", 2, id="swap"),
    param("ab", "acb", 1, id="one-insert"),
    param("kitten", "sitting", 3, id="kitten-sitting"),
    param("abc", "abc", 0, id="identical"),
    param("a" * 500, "b" * 500, 500, id="max-all-replace"),
    param("", "a" * 500, 500, id="max-insert"),
    param("a" * 499 + "b", "b" + "a" * 499, 2, id="shift-by-one"),
])
def test_examples_and_boundaries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus empty strings, swaps, inserts, and
    500-character strings."""
    check(lambda: Solution().minDistance(a, b), expected, inputs={"word1": a, "word2": b})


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
    search over single-character inserts, deletes, and replaces."""
    words = ["".join(x) for n in range(4) for x in product("ab", repeat=n)]
    solver = Solution()
    for a in words:
        distances = edit_graph_distances(a, 3)
        for b in words:
            check(lambda: solver.minDistance(a, b), distances[b], inputs={"word1": a, "word2": b})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
