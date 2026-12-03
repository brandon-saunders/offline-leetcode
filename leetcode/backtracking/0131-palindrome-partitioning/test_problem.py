from itertools import product

import pytest

from problem import Solution


def normalize(result):
    rows = [tuple(row) for row in result]
    assert len(rows) == len(set(rows)), "Duplicate partitions returned"
    return set(rows)


def cut_oracle(s):
    result = set()
    for mask in range(1 << (len(s) - 1)):
        ends = [i + 1 for i in range(len(s) - 1) if mask & (1 << i)] + [len(s)]
        starts = [0] + ends[:-1]
        pieces = tuple(s[a:b] for a, b in zip(starts, ends))
        if all(p == p[::-1] for p in pieces):
            result.add(pieces)
    return result


@pytest.mark.parametrize(("s", "expected"), [
    ("aab", [["a", "a", "b"], ["aa", "b"]]),
    ("a", [["a"]]),
    ("aba", [["a", "b", "a"], ["aba"]]),
    ("abba", [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]]),
    ("abc", [["a", "b", "c"]]),
])
def test_examples_and_shapes(s, expected):
    assert normalize(Solution().partition(s)) == normalize(expected)


@pytest.mark.parametrize("length", range(1, 8))
def test_exhaustive_binary_strings(length):
    solver = Solution()
    for chars in product("ab", repeat=length):
        s = "".join(chars)
        assert normalize(solver.partition(s)) == cut_oracle(s)


@pytest.mark.parametrize("s", ["a" * 16, "abcdefghijklmnop", "ab" * 8])
def test_maximum_length(s):
    assert normalize(Solution().partition(s)) == cut_oracle(s)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
