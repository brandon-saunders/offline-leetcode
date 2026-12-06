from itertools import combinations, product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(candidates, target, expected):
    actual = Solution().combinationSum(candidates[:], target)
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Duplicate combinations"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}, repr((candidates, target))


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    param([2, 3, 6, 7], 7, [[2, 2, 3], [7]], id="example-1"),
    param([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]], id="example-2"),
    param([2], 1, [], id="target-below-candidate",
          marks=hint("Every candidate is larger than the target, so there are no combinations.")),
    param([2], 40, [[2] * 20], id="deep-reuse",
          marks=hint("The only answer reuses 2 twenty times. The recursion must allow the same index again.")),
    param([40], 40, [[40]], id="single-candidate-equals-target",
          marks=hint("One candidate equal to the target is one combination of length 1.")),
    param([3], 40, [], id="not-divisible",
          marks=hint("40 is not a multiple of 3, so no number of 3s reaches it.")),
    param([8, 3, 2], 7, [[2, 2, 3]], id="unsorted-input",
          marks=hint("Candidates arrive unsorted. If you prune with break, sort first or you stop before reaching 2.")),
    param(list(range(11, 41)), 1, [], id="target-one",
          marks=hint("Target 1 is below every candidate (11-40), so the answer is empty.")),
    param(list(range(11, 41)), 11, [[11]], id="smallest-candidate",
          marks=hint("Only the smallest candidate fits. Larger ones overshoot at once.")),
])
def test_examples_and_boundaries(candidates, target, expected):
    """Examples and edge cases: the two LeetCode examples plus targets below every candidate, deep reuse
    of one value, unsorted input, and candidates 11-40. Each combination may appear in any order,
    but only once.

    - Recurse from the current index i, not i + 1, so a candidate can be reused. Starting at i + 1 loses [2, 2, 3].
    - Recurse from i, not 0, or [2, 3] and [3, 2] both appear and the duplicate check fails.
    - Append a copy of the path (path[:]). Appending path itself leaves every result empty after backtracking.
    """
    check(candidates, target, expected)


def test_small_inputs_against_count_vectors():
    """Brute-force check: every set of 1-3 distinct values from 2-6 (passed in descending order) and every
    target 1-12, compared against enumerating how many copies of each value to use. The Message line
    shows the candidates and target.

    - Candidates arrive in descending order. A `break` on candidate > remaining without sorting skips smaller values that would fit.
    - Duplicate combinations in a different order mean the loop restarts at index 0 instead of the current index.
    """
    # Enumerate multiplicities, not the search paths used by a typical solver.
    for size in range(1, 4):
        for values in combinations(range(2, 7), size):
            for target in range(1, 13):
                expected = []
                for counts in product(*(range(target // v + 1) for v in values)):
                    if sum(v * c for v, c in zip(values, counts)) == target:
                        expected.append([v for v, c in zip(values, counts) for _ in range(c)])
                check(list(reversed(values)), target, expected)


def test_repeated_calls():
    """Edge case: one Solution instance answers ([2], 4) and then ([3], 4); the first result must still be
    [[2, 2]] and the second [].

    - Keep the result list local to the call. A shared list makes the second call return [[2, 2]].
    - Do not return a list that a later call appends to.
    """
    solver = Solution()
    first = solver.combinationSum([2], 4)
    assert solver.combinationSum([3], 4) == []
    assert first == [[2, 2]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
