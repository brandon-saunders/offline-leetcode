from itertools import combinations

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(nums, expected):
    actual = Solution().subsets(nums[:])
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Repeated subsets"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}, repr(nums)


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]], id="example-1"),
    param([0], [[], [0]], id="example-2"),
    param([-10], [[], [-10]], id="single-negative",
          marks=hint("One value gives two subsets: [] and [-10].")),
])
def test_examples_and_singleton(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus a single negative value. Subsets may come in
    any order, and the empty subset must be included.

    - Record the current path at every call, not only at leaves. Recording only full-length paths returns just [[1, 2, 3]].
    - Include []. Starting the result list without it, or recording only after appending, drops the empty subset.
    - Append a copy of the path, not the path list itself.
    """
    check(nums, expected)


def test_small_unique_inputs():
    """Brute-force check: every set of 1-5 distinct values from [-10, -1, 0, 2, 10], passed in descending
    order, compared against all combinations of every length. The Message line shows the input.

    - Recurse from i + 1 so each value is used once per subset. Recursing from i repeats values.
    - Values include 0 and negatives. Do not use a value as a used flag or index.
    """
    for size in range(1, 6):
        for nums in combinations([-10, -1, 0, 2, 10], size):
            expected = [row for length in range(size + 1) for row in combinations(nums, length)]
            check(list(reversed(nums)), expected)


def test_maximum_length():
    """Edge case: ten distinct values, the maximum length, which have 2^10 = 1,024 subsets.

    - In an iterative build, extend from a snapshot (for row in result[:]). Looping over the list you are appending to never ends.
    - Each subset must be its own list. Sharing one list object makes all rows equal.
    """
    nums = [10, -10, 0, -1, 1, -2, 2, -3, 3, 4]
    expected = [row for size in range(11) for row in combinations(nums, size)]
    check(nums, expected)


def test_repeated_calls():
    """Edge case: one Solution instance is called twice; the first result must not change after the
    second call.

    - Keep the result list local to the method call. A list stored on the class or instance collects rows from both calls.
    - Do not return a list that a later call appends to or clears.
    """
    solver = Solution()
    first = solver.subsets([1])
    second = solver.subsets([2])
    assert {tuple(row) for row in first} == {(), (1,)}
    assert {tuple(row) for row in second} == {(), (2,)}


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
