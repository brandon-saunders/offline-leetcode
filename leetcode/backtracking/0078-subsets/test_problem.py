from itertools import combinations

import pytest

from problem import Solution


def check(nums, expected):
    actual = Solution().subsets(nums[:])
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Repeated subsets"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),
    ([0], [[], [0]]),
    ([-10], [[], [-10]]),
])
def test_examples_and_singleton(nums, expected):
    check(nums, expected)


def test_small_unique_inputs():
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            expected = [row for length in range(size + 1) for row in combinations(nums, length)]
            check(list(reversed(nums)), expected)


def test_maximum_length():
    nums = [10, -10, 0, -1, 1, -2, 2, -3, 3, 4]
    expected = [row for size in range(11) for row in combinations(nums, size)]
    check(nums, expected)


def test_repeated_calls():
    solver = Solution()
    first = solver.subsets([1])
    second = solver.subsets([2])
    assert {tuple(row) for row in first} == {(), (1,)}
    assert {tuple(row) for row in second} == {(), (2,)}


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
