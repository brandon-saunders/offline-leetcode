from itertools import product

import pytest

from problem import Solution


def canonical(result):
    normalized = [tuple(sorted(subset)) for subset in result]
    assert len(normalized) == len(set(normalized)), "Duplicate subsets returned"
    return set(normalized)


def expected_subsets(nums):
    return {tuple(sorted(nums[i] for i in range(len(nums)) if mask & (1 << i)))
            for mask in range(1 << len(nums))}


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 2], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]),
    ([0], [[], [0]]),
    ([2, 2, 2], [[], [2], [2, 2], [2, 2, 2]]),
    ([-10, 10, -10], [[], [-10], [10], [-10, -10], [-10, 10], [-10, -10, 10]]),
])
def test_examples_and_multiplicities(nums, expected):
    assert canonical(Solution().subsetsWithDup(nums[:])) == canonical(expected)


@pytest.mark.parametrize("length", range(1, 6))
def test_all_small_inputs(length):
    solver = Solution()
    for values in product((-1, 0, 1), repeat=length):
        nums = list(values)
        assert canonical(solver.subsetsWithDup(nums[:])) == expected_subsets(nums)


@pytest.mark.parametrize("nums", [[-10] * 10, list(range(-5, 5)), [2, 1] * 5])
def test_maximum_length(nums):
    assert canonical(Solution().subsetsWithDup(nums[:])) == expected_subsets(nums)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
