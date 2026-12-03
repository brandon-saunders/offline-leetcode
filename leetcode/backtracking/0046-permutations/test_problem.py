from itertools import combinations, permutations

import pytest

from problem import Solution


def check(nums, expected):
    actual = Solution().permute(nums[:])
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(row) for row in actual]
    assert len(normalized) == len(set(normalized)), "Repeated permutations"
    assert set(normalized) == {tuple(row) for row in expected}


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
    ([0, 1], [[0, 1], [1, 0]]),
    ([1], [[1]]),
    ([-10], [[-10]]),
])
def test_examples(nums, expected):
    check(nums, expected)


def test_small_domains():
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            check(list(reversed(nums)), permutations(nums))


def test_maximum_length():
    nums = [10, -10, 0, 3, -2, 1]
    check(nums, permutations(nums))


def test_repeated_calls():
    solver = Solution()
    first = solver.permute([0, 1])
    assert solver.permute([2]) == [[2]]
    assert {tuple(row) for row in first} == {(0, 1), (1, 0)}


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
