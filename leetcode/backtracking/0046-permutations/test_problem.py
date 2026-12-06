from itertools import combinations, permutations

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_case(nums, expected, solver=None):
    wanted = {tuple(row) for row in expected}
    solver = solver or Solution()

    def valid(actual):
        assert isinstance(actual, list), "the answer must be a list"
        assert all(isinstance(row, list) for row in actual), "every permutation must be a list"
        normalized = [tuple(row) for row in actual]
        assert len(normalized) == len(set(normalized)), "a permutation appears more than once"
        missing = sorted(wanted - set(normalized))
        extra = sorted(set(normalized) - wanted)
        assert not missing, f"missing permutations: {[list(row) for row in missing[:10]]}"
        assert not extra, f"rows that are not permutations of nums: {[list(row) for row in extra[:10]]}"
        return True

    return check(lambda: solver.permute(nums[:]), [list(row) for row in sorted(wanted)],
                 inputs={"nums": nums}, valid=valid, note="rows in any order")


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], id="example-1"),
    param([0, 1], [[0, 1], [1, 0]], id="example-2"),
    param([1], [[1]], id="example-3"),
    param([-10], [[-10]], id="single-negative"),
])
def test_examples(nums, expected):
    """Examples: the three LeetCode examples plus a single negative value. Rows may come in any order,
    but each permutation must appear exactly once."""
    check_case(nums, expected)


def test_small_domains():
    """Brute-force check: every set of 1-5 distinct values from [-10, -1, 0, 2, 10], passed in descending
    order, compared against itertools.permutations."""
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            check_case(list(reversed(nums)), permutations(nums))


def test_maximum_length():
    """Edge case: six distinct values, the maximum length, which have 720 permutations."""
    nums = [10, -10, 0, 3, -2, 1]
    check_case(nums, permutations(nums))


def test_repeated_calls():
    """Edge case: one Solution instance is called twice; the first result must not change after the
    second call."""
    solver = Solution()
    first = check_case([0, 1], [[0, 1], [1, 0]], solver)

    def valid(second):
        assert second == [[2]], "the answer must be [[2]]"
        assert {tuple(row) for row in first} == {(0, 1), (1, 0)}, \
            f"the first call's result changed to {first!r} after this call"
        return True

    check(lambda: solver.permute([2]), [[2]], inputs={"nums": [2]}, valid=valid)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
