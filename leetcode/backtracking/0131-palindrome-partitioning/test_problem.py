from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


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
    param("aab", [["a", "a", "b"], ["aa", "b"]], id="example-1"),
    param("a", [["a"]], id="example-2"),
    param("aba", [["a", "b", "a"], ["aba"]], id="odd-palindrome",
          marks=hint("The whole string is an odd-length palindrome, so ['aba'] is one partition.")),
    param("abba", [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]], id="even-palindrome",
          marks=hint("Even-length palindromes 'bb' and 'abba' each give a partition.")),
    param("abc", [["a", "b", "c"]], id="no-long-palindromes",
          marks=hint("No substring longer than 1 is a palindrome, so only single letters work.")),
])
def test_examples_and_shapes(s, expected):
    """Examples and edge cases: the two LeetCode examples plus odd and even palindromes and a string with
    no palindrome longer than one letter. Partitions may come in any order.

    - Try every end index from start to len(s) - 1 inclusive. Stopping one short misses the whole-string piece like 'abba'.
    - Record a partition only when start == len(s), and append a copy of the path.
    - Check s[start:end + 1] for being a palindrome, not s[start:end]. The slice end is exclusive.
    """
    assert normalize(Solution().partition(s)) == normalize(expected)


@pytest.mark.parametrize("length", range(1, 8))
def test_exhaustive_binary_strings(length):
    """Brute-force check: every string of the given length (1-7) over 'ab', compared against all 2^(n-1) ways
    to cut it, keeping those where every piece is a palindrome. The Message line shows the string.

    - Missing partitions usually mean an off-by-one in the end index or palindrome slice.
    - "Duplicate partitions returned" means the same cut is reached twice. Recurse once per end index.
    - One solver handles many strings in a row. Reset the result list and any palindrome table per call.
    """
    solver = Solution()
    for chars in product("ab", repeat=length):
        s = "".join(chars)
        assert normalize(solver.partition(s)) == cut_oracle(s), repr(s)


@pytest.mark.parametrize("s", [
    param("a" * 16, id="all-same",
          marks=hint("Every substring is a palindrome, so all 2^15 = 32,768 cuts are valid. This is the largest output.")),
    param("abcdefghijklmnop", id="all-distinct", marks=hint("Only single letters are palindromes, so there is one partition.")),
    param("ab" * 8, id="alternating", marks=hint("Odd-length pieces like 'aba' and 'babab' are palindromes; even-length pieces are not.")),
])
def test_maximum_length(s):
    """Performance: strings of length 16 (the maximum) with all-equal, all-distinct, and alternating letters.

    - Rechecking each substring with s[i:j] == s[i:j][::-1] at every node is slower. Precompute a palindrome table with dp[i][j] = s[i] == s[j] and dp[i + 1][j - 1].
    - Return a list of lists of strings. Joining the pieces of a partition into one string fails the comparison.
    """
    assert normalize(Solution().partition(s)) == cut_oracle(s)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
