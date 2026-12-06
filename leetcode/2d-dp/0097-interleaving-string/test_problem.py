from itertools import combinations, product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("a", "b", "target", "expected"), [
    param("aabcc", "dbbca", "aadbbcbcac", True, id="example-1"),
    param("aabcc", "dbbca", "aadbbbaccc", False, id="example-2"),
    param("", "", "", True, id="example-3"),
    param("", "abc", "abc", True, id="first-empty", marks=hint("With s1 empty, s3 must equal s2. The first row of the table handles this.")),
    param("abc", "", "abc", True, id="second-empty", marks=hint("With s2 empty, s3 must equal s1. The first column handles this.")),
    param("", "ab", "ba", False, id="order-kept", marks=hint("Characters from one string must keep their order; 'ab' cannot become 'ba'.")),
    param("a", "b", "a", False, id="target-too-short", marks=hint("len(s1) + len(s2) is 2 and s3 has length 1. Check the lengths first.")),
    param("a", "b", "abc", False, id="target-too-long", marks=hint("s3 is longer than s1 + s2 together.")),
    param("aa", "ab", "abaa", True, id="second-first", marks=hint("Take all of s2 ('ab') first, then s1 ('aa').")),
    param("ab", "cd", "adbc", False, id="order-broken", marks=hint("'d' comes before 'c' in s3, but s2 is 'cd'.")),
    param("a", "a", "ab", False, id="right-length-wrong-chars", marks=hint("The lengths add up, but 'b' is in neither string.")),
    param("a" * 100, "b" * 100, "ab" * 100, True, id="max-alternating", marks=hint("Alternate one character from each string, 100 times.")),
    param("a" * 100, "a" * 99 + "b", "a" * 198 + "ba", True, id="max-late-b",
          marks=hint("One a from s1 must be saved for the end. Taking from s1 whenever it matches runs out too early.")),
    param("a" * 100, "a" * 100, "a" * 199 + "b", False, id="max-no-b",
          marks=hint("No 'b' anywhere in s1 or s2. Recursion without memo explores about C(200, 100) paths here.")),
])
def test_examples_and_boundaries(a, b, target, expected):
    """Examples and edge cases: the three LeetCode examples plus empty strings, wrong lengths, order
    violations, and 100-character strings.

    - Return False right away if len(s1) + len(s2) != len(s3). Otherwise index errors or false Trues follow.
    - dp[i][j] is True if (dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]) or (dp[i][j - 1] and s2[j - 1] == s3[i + j - 1]).
    - Two pointers that greedily take from s1 when both match fail when the choice matters. Try both branches with memo.
    - Return a bool; the test uses `is`.
    """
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
    """Brute-force check: every pair of strings of length 0-2 over 'ab' and every target of the right
    length, compared against the set of all merges. The Message line shows (s1, s2, s3).

    - When s1[i - 1] and s2[j - 1] both match s3, either branch may be the right one; check both.
    - With a 1D table, set dp[0] for each new row from the previous dp[0] and s1 only.
    - Empty s1 or s2 must still work through the first row and column.
    """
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
