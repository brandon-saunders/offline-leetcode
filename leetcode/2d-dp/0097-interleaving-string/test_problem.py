from itertools import combinations, product

import pytest

from problem import Solution


@pytest.mark.parametrize(("a", "b", "target", "expected"), [
    ("aabcc", "dbbca", "aadbbcbcac", True),
    ("aabcc", "dbbca", "aadbbbaccc", False), ("", "", "", True),
    ("", "abc", "abc", True), ("abc", "", "abc", True),
    ("", "ab", "ba", False), ("a", "b", "a", False),
    ("a", "b", "abc", False), ("aa", "ab", "abaa", True),
    ("ab", "cd", "adbc", False), ("a", "a", "ab", False),
    ("a" * 100, "b" * 100, "ab" * 100, True),
    ("a" * 100, "a" * 99 + "b", "a" * 198 + "ba", True),
    ("a" * 100, "a" * 100, "a" * 199 + "b", False),
])
def test_examples_and_boundaries(a, b, target, expected):
    assert Solution().isInterleave(a, b, target) is expected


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
    words = ["".join(x) for n in range(3) for x in product("ab", repeat=n)]
    solver = Solution()
    for a in words:
        for b in words:
            possible = all_merges(a, b)
            for chars in product("ab", repeat=len(a) + len(b)):
                target = "".join(chars)
                assert solver.isInterleave(a, b, target) is (target in possible), (a, b, target)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
