from itertools import combinations_with_replacement

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(candidates, target, expected):
    actual = Solution().combinationSum2(candidates[:], target)
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Duplicate combinations"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}, repr((candidates, target))


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    param([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]], id="example-1"),
    param([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]], id="example-2"),
    param([1], 2, [], id="no-reuse",
          marks=hint("Each candidate is used at most once, so a single 1 cannot make 2.")),
    param([1], 1, [[1]], id="single-match", marks=hint("One candidate equal to the target is one combination.")),
    param([50], 30, [], id="candidate-too-large", marks=hint("The only candidate is larger than the target.")),
    param([1, 1, 1, 2, 2], 4, [[1, 1, 2], [2, 2]], id="duplicate-values",
          marks=hint("Three 1s and two 2s give [1, 1, 2] once, not once per choice of which 1s.")),
    param([1] * 100, 30, [[1] * 30], id="hundred-ones",
          marks=hint("Only one distinct combination exists. Without skipping equal siblings the search explores C(100, 30) paths.")),
    param([2] * 100, 29, [], id="odd-target-all-twos",
          marks=hint("Sums of 2s are even, so 29 is unreachable. This needs duplicate skipping to finish quickly.")),
    param([50] * 100, 1, [], id="all-too-large",
          marks=hint("Every candidate exceeds the target. Sort and break on the first one that is too large.")),
    param([30], 30, [[30]], id="max-target-single", marks=hint("A single candidate equal to the max target 30.")),
])
def test_examples_and_boundaries(candidates, target, expected):
    """Examples and edge cases: the two LeetCode examples plus no-reuse cases, repeated values, and
    100 equal candidates. Each combination may appear in any order, but only once.

    - Sort, then inside the loop skip candidates[i] when i > start and candidates[i] == candidates[i - 1]. That keeps one branch per distinct value at each depth.
    - Recurse with i + 1, not i. Reusing the same index lets a single 1 make 2.
    - Skipping with i > 0 instead of i > start drops valid answers like [1, 1, 6].
    """
    check(candidates, target, expected)


def test_small_multisets_against_index_subsets():
    """Brute-force check: every multiset of 1-5 values from 1-4 (passed in descending order) and every
    target 1-8, compared against all index subsets grouped by sum. The Message line shows the
    candidates and target.

    - Candidates arrive in descending order. Sort before the duplicate skip, or equal values are not adjacent.
    - A "Duplicate combinations" failure means equal siblings are not skipped at the same depth.
    - Missing combinations that use a value twice mean the skip uses i > 0 instead of i > start.
    """
    for size in range(1, 6):
        for values in combinations_with_replacement(range(1, 5), size):
            by_sum = {}
            for mask in range(1 << size):
                chosen = tuple(values[i] for i in range(size) if mask & (1 << i))
                by_sum.setdefault(sum(chosen), set()).add(chosen)
            for target in range(1, 9):
                check(list(reversed(values)), target, by_sum.get(target, set()))


def test_repeated_calls():
    """Edge case: one Solution instance answers ([1, 1], 2) and then ([1], 2); the first result must still
    be [[1, 1]] and the second [].

    - Keep the result list local to the call. A shared list makes the second call return [[1, 1]].
    - Do not return a list that a later call appends to.
    """
    solver = Solution()
    first = solver.combinationSum2([1, 1], 2)
    assert solver.combinationSum2([1], 2) == []
    assert first == [[1, 1]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
