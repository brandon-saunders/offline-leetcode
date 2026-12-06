from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def canonical(result):
    normalized = [tuple(sorted(subset)) for subset in result]
    assert len(normalized) == len(set(normalized)), "a subset appears more than once"
    return set(normalized)


def expected_subsets(nums):
    return {tuple(sorted(nums[i] for i in range(len(nums)) if mask & (1 << i)))
            for mask in range(1 << len(nums))}


def check_case(nums, expected, solver=None):
    wanted = {tuple(sorted(row)) for row in expected}
    solver = solver or Solution()

    def valid(actual):
        found = canonical(actual)
        missing = sorted(wanted - found)
        extra = sorted(found - wanted)
        assert not missing, f"missing subsets: {[list(row) for row in missing[:10]]}"
        assert not extra, f"subsets that should not be there: {[list(row) for row in extra[:10]]}"
        return True

    check(lambda: solver.subsetsWithDup(nums[:]), [list(row) for row in sorted(wanted, key=lambda r: (len(r), r))],
          inputs={"nums": nums}, valid=valid, note="subsets in any order, values within a subset in any order")


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 2], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]], id="example-1"),
    param([0], [[], [0]], id="example-2"),
    param([2, 2, 2], [[], [2], [2, 2], [2, 2, 2]], id="all-equal"),
    param([-10, 10, -10], [[], [-10], [10], [-10, -10], [-10, 10], [-10, -10, 10]], id="unsorted-duplicates"),
])
def test_examples_and_multiplicities(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus all-equal values and duplicates that are not
    adjacent. Subsets may come in any order, but each must appear exactly once."""
    check_case(nums, expected)


@pytest.mark.parametrize("length", range(1, 6))
def test_all_small_inputs(length):
    """Brute-force check: every array of the given length (1-5) over (-1, 0, 1), compared against all index
    subsets as sorted tuples. One Solution instance answers every array."""
    solver = Solution()
    for values in product((-1, 0, 1), repeat=length):
        nums = list(values)
        check_case(nums, expected_subsets(nums), solver)


@pytest.mark.parametrize("nums", [
    param([-10] * 10, id="ten-equal"),
    param(list(range(-5, 5)), id="ten-distinct"),
    param([2, 1] * 5, id="two-values-interleaved"),
])
def test_maximum_length(nums):
    """Edge cases: length-10 inputs (the maximum) with all-equal, all-distinct, and interleaved values."""
    check_case(nums, expected_subsets(nums))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
