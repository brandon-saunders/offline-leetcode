import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(2, [0, 1, 1], id="example-1"),
        param(5, [0, 1, 1, 2, 1, 2], id="example-2"),
        param(0, [0], id="zero", marks=hint("n = 0 returns [0], a list of length 1, not an empty list.")),
        param(1, [0, 1], id="one", marks=hint("n = 1 returns [0, 1]; the loop must include n itself.")),
    ],
)
def test_examples_and_zero(n, expected):
    """Examples and edge cases: the two LeetCode examples plus n = 0 and n = 1.

    - The result has n + 1 entries, for 0 through n. range(n) or a list of length n drops the last value.
    - With the DP counts[i] = counts[i >> 1] + (i & 1), allocate [0] * (n + 1) first so counts[0] exists when n = 0.
    """
    assert Solution().countBits(n) == expected


@pytest.mark.parametrize("n", [3, 7, 8, 15, 16, 31, 32, 63, 64, 255, 256, 100000])
def test_complete_counts(n):
    """Brute-force check: for n at and around powers of two up to 256, and n = 100,000, the full list
    compared against int.bit_count for each value.

    - Values right at a power of two (8, 16, 32, ...) have one set bit. counts[i] = counts[i - 1] + 1 is wrong there; use counts[i >> 1] + (i & 1) or counts[i & (i - 1)] + 1.
    - n = 100,000 needs O(n) total. Counting bits per number with a loop is O(n log n) and passes, but the DP is the intended O(n) answer.
    """
    result = Solution().countBits(n)
    assert isinstance(result, list)
    assert len(result) == n + 1
    assert result == [value.bit_count() for value in range(n + 1)]


def test_repeated_calls():
    """Edge case: one Solution object called with n = 2, then 0, then 2 again.

    - Do not keep the counts list on self or as a default argument; each call must build a fresh list of length n + 1.
    """
    solution = Solution()
    assert solution.countBits(2) == [0, 1, 1]
    assert solution.countBits(0) == [0]
    assert solution.countBits(2) == [0, 1, 1]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
