from itertools import combinations, product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("a", "b", "target", "expected"), [
    param("aabcc", "dbbca", "aadbbcbcac", True, id="example-1"),
    param("aabcc", "dbbca", "aadbbbaccc", False, id="example-2"),
    param("", "", "", True, id="example-3"),
    param("", "abc", "abc", True, id="first-empty"),
    param("abc", "", "abc", True, id="second-empty"),
    param("", "ab", "ba", False, id="order-kept"),
    param("a", "b", "a", False, id="target-too-short"),
    param("a", "b", "abc", False, id="target-too-long"),
    param("aa", "ab", "abaa", True, id="second-first"),
    param("ab", "cd", "adbc", False, id="order-broken"),
    param("a", "a", "ab", False, id="right-length-wrong-chars"),
    param("a" * 100, "b" * 100, "ab" * 100, True, id="max-alternating"),
    param("a" * 100, "a" * 99 + "b", "a" * 198 + "ba", True, id="max-late-b"),
    param("a" * 100, "a" * 100, "a" * 199 + "b", False, id="max-no-b"),
])
def test_examples_and_boundaries(a, b, target, expected):
    """Examples and edge cases: the three LeetCode examples plus empty strings, wrong lengths, order
    violations, and 100-character strings."""
    check(lambda: Solution().isInterleave(a, b, target), expected, inputs={"s1": a, "s2": b, "s3": target})


def all_merges(a, b):
    outputs = set()
    for positions in combinations(range(len(a) + len(b)), len(a)):
        positions = set(positions)
        ai = bi = 0
        result = []
        for index in range(len(a) + len(b)):
            if index in positions:
                result.append(a[ai])
                ai += 1
            else:
                result.append(b[bi])
                bi += 1
        outputs.add("".join(result))
    return outputs


def test_all_short_source_assignments():
    """Brute-force check: every pair of strings of length 0-2 over 'ab' and every target of the right
    length, compared against the set of all merges."""
    words = ["".join(x) for n in range(3) for x in product("ab", repeat=n)]
    solver = Solution()
    for a in words:
        for b in words:
            possible = all_merges(a, b)
            for chars in product("ab", repeat=len(a) + len(b)):
                target = "".join(chars)
                check(lambda: solver.isInterleave(a, b, target), target in possible,
                      inputs={"s1": a, "s2": b, "s3": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
