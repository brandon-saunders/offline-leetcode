from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def normalize(result):
    rows = [tuple(row) for row in result]
    assert len(rows) == len(set(rows)), "a partition appears more than once"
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


def check_case(s, expected, solver=None):
    wanted = {tuple(row) for row in expected}
    solver = solver or Solution()

    def valid(actual):
        found = normalize(actual)
        missing = sorted(wanted - found)
        extra = sorted(found - wanted)
        assert not missing, f"missing partitions: {[list(row) for row in missing[:10]]}"
        assert not extra, f"partitions that should not be there: {[list(row) for row in extra[:10]]}"
        return True

    check(lambda: solver.partition(s), [list(row) for row in sorted(wanted)],
          inputs={"s": s}, valid=valid, note="partitions in any order")


@pytest.mark.parametrize(("s", "expected"), [
    param("aab", [["a", "a", "b"], ["aa", "b"]], id="example-1"),
    param("a", [["a"]], id="example-2"),
    param("aba", [["a", "b", "a"], ["aba"]], id="odd-palindrome"),
    param("abba", [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]], id="even-palindrome"),
    param("abc", [["a", "b", "c"]], id="no-long-palindromes"),
])
def test_examples_and_shapes(s, expected):
    """Examples and edge cases: the two LeetCode examples plus odd and even palindromes and a string with
    no palindrome longer than one letter. Partitions may come in any order."""
    check_case(s, expected)


@pytest.mark.parametrize("length", range(1, 8))
def test_exhaustive_binary_strings(length):
    """Brute-force check: every string of the given length (1-7) over 'ab', compared against all 2^(n-1) ways
    to cut it, keeping those where every piece is a palindrome. One Solution instance answers every string."""
    solver = Solution()
    for chars in product("ab", repeat=length):
        s = "".join(chars)
        check_case(s, cut_oracle(s), solver)


@pytest.mark.parametrize("s", [
    param("a" * 16, id="all-same"),
    param("abcdefghijklmnop", id="all-distinct"),
    param("ab" * 8, id="alternating"),
])
def test_maximum_length(s):
    """Performance: strings of length 16 (the maximum) with all-equal, all-distinct, and alternating letters."""
    check_case(s, cut_oracle(s))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
