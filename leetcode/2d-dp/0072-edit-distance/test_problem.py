from collections import deque
from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("a", "b", "expected"), [
    ("horse", "ros", 3), ("intention", "execution", 5),
    ("", "", 0), ("", "abc", 3), ("abc", "", 3),
    ("a", "b", 1), ("ab", "ba", 2), ("ab", "acb", 1),
    ("kitten", "sitting", 3), ("abc", "abc", 0),
    ("a" * 500, "b" * 500, 500), ("", "a" * 500, 500),
    ("a" * 499 + "b", "b" + "a" * 499, 2),
])
def test_examples_and_boundaries(a, b, expected):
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
