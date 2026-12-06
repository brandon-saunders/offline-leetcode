from itertools import combinations, permutations

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(nums, expected):
    actual = Solution().permute(nums[:])
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(row) for row in actual]
    assert len(normalized) == len(set(normalized)), "Repeated permutations"
    assert set(normalized) == {tuple(row) for row in expected}, repr(nums)


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], id="example-1"),
    param([0, 1], [[0, 1], [1, 0]], id="example-2"),
    param([1], [[1]], id="example-3"),
    param([-10], [[-10]], id="single-negative",
          marks=hint("A single negative value has one permutation. Do not use values as list indexes or as a used-flag sentinel.")),
])
def test_examples(nums, expected):
    """Examples: the three LeetCode examples plus a single negative value. Rows may come in any order,
    but each permutation must appear exactly once.

    - Append a copy of the path (path[:]) when its length reaches len(nums). Appending path itself leaves empty rows after backtracking.
    - Mark a value used before recursing and unmark it after. A used flag that is never cleared returns only the first permutation.
    - With in-place swapping, swap back after the recursive call, or later branches start from a scrambled array.
    """
    check(nums, expected)


def test_small_domains():
    """Brute-force check: every set of 1-5 distinct values from [-10, -1, 0, 2, 10], passed in descending
    order, compared against itertools.permutations. The Message line shows the input that broke.

    - Values include 0 and negatives. A used marker that sets nums[i] = 0 or -1 collides with real values.
    - Missing permutations usually mean the swap or used flag is not undone after the recursive call.
    """
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            check(list(reversed(nums)), permutations(nums))


def test_maximum_length():
    """Edge case: six distinct values, the maximum length, which have 720 permutations.

    - Each permutation must be a separate list. Sharing one list object across rows makes all 720 rows identical.
    - n! growth is expected here. Building each row with a list copy at the leaf is fine.
    """
    nums = [10, -10, 0, 3, -2, 1]
    check(nums, permutations(nums))


def test_repeated_calls():
    """Edge case: one Solution instance is called twice; the first result must not change after the
    second call.

    - Keep the result list local to the method call. A list stored on the class or instance collects rows from both calls.
    - Do not return a list that a later call appends to or clears.
    """
    solver = Solution()
    first = solver.permute([0, 1])
    assert solver.permute([2]) == [[2]]
    assert {tuple(row) for row in first} == {(0, 1), (1, 0)}


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
