import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(2, [0, 1, 1], id="example-1"),
        param(5, [0, 1, 1, 2, 1, 2], id="example-2"),
        param(0, [0], id="zero"),
        param(1, [0, 1], id="one"),
    ],
)
def test_examples_and_zero(n, expected):
    """Examples and edge cases: the two LeetCode examples plus n = 0 and n = 1."""
    check(lambda: Solution().countBits(n), expected, inputs={"n": n})


@pytest.mark.parametrize("n", [3, 7, 8, 15, 16, 31, 32, 63, 64, 255, 256, 100000])
def test_complete_counts(n):
    """Brute-force check: for n at and around powers of two up to 256, and n = 100,000, the full list
    compared against int.bit_count for each value."""
    expected = [value.bit_count() for value in range(n + 1)]

    def valid(result):
        assert isinstance(result, list), "the answer must be a list"
        assert len(result) == n + 1, f"the list has {len(result)} entries, not n + 1 = {n + 1}"
        return result == expected

    check(lambda: Solution().countBits(n), expected, inputs={"n": n}, valid=valid)


def test_repeated_calls():
    """Edge case: one Solution object called with n = 2, then 0, then 2 again."""
    solution = Solution()
    check(lambda: solution.countBits(2), [0, 1, 1], inputs={"n": 2})
    check(lambda: solution.countBits(0), [0], inputs={"n": 0})
    check(lambda: solution.countBits(2), [0, 1, 1], inputs={"n": 2})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
