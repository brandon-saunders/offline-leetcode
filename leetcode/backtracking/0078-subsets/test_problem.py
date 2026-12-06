from itertools import combinations

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_case(nums, expected, solver=None, also=None):
    wanted = {tuple(sorted(row)) for row in expected}
    solver = solver or Solution()

    def valid(actual):
        assert isinstance(actual, list), "the answer must be a list"
        assert all(isinstance(row, list) for row in actual), "every subset must be a list"
        normalized = [tuple(sorted(row)) for row in actual]
        assert len(normalized) == len(set(normalized)), "a subset appears more than once"
        missing = sorted(wanted - set(normalized))
        extra = sorted(set(normalized) - wanted)
        assert not missing, f"missing subsets: {[list(row) for row in missing[:10]]}"
        assert not extra, f"subsets that should not be there: {[list(row) for row in extra[:10]]}"
        if also:
            also()
        return True

    return check(lambda: solver.subsets(nums[:]), [list(row) for row in sorted(wanted, key=lambda r: (len(r), r))],
                 inputs={"nums": nums}, valid=valid,
                 note="subsets in any order, values within a subset in any order")


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]], id="example-1"),
    param([0], [[], [0]], id="example-2"),
    param([-10], [[], [-10]], id="single-negative"),
])
def test_examples_and_singleton(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus a single negative value. Subsets may come in
    any order, and the empty subset must be included."""
    check_case(nums, expected)


def test_small_unique_inputs():
    """Brute-force check: every set of 1-5 distinct values from [-10, -1, 0, 2, 10], passed in descending
    order, compared against all combinations of every length."""
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            expected = [row for length in range(size + 1) for row in combinations(nums, length)]
            check_case(list(reversed(nums)), expected)


def test_maximum_length():
    """Edge case: ten distinct values, the maximum length, which have 2^10 = 1,024 subsets."""
    nums = [10, -10, 0, -1, 1, -2, 2, -3, 3, 4]
    expected = [row for size in range(11) for row in combinations(nums, size)]
    check_case(nums, expected)


def test_repeated_calls():
    """Edge case: one Solution instance is called twice; the first result must not change after the
    second call."""
    solver = Solution()
    first = check_case([1], [[], [1]], solver)

    def first_unchanged():
        assert {tuple(row) for row in first} == {(), (1,)}, \
            f"the first call's result changed to {first!r} after the second call"

    check_case([2], [[], [2]], solver, also=first_unchanged)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
