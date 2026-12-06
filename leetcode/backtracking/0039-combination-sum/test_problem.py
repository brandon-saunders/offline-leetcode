from itertools import combinations, product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_case(candidates, target, expected):
    wanted = {tuple(sorted(row)) for row in expected}

    def valid(actual):
        assert isinstance(actual, list), "the answer must be a list"
        assert all(isinstance(row, list) for row in actual), "every combination must be a list"
        normalized = [tuple(sorted(row)) for row in actual]
        assert len(normalized) == len(set(normalized)), "a combination appears more than once"
        missing = sorted(wanted - set(normalized))
        extra = sorted(set(normalized) - wanted)
        assert not missing, f"missing combinations: {[list(row) for row in missing[:10]]}"
        assert not extra, f"combinations that should not be there: {[list(row) for row in extra[:10]]}"
        return True

    check(lambda: Solution().combinationSum(candidates[:], target), [list(row) for row in sorted(wanted)],
          inputs={"candidates": candidates, "target": target}, valid=valid,
          note="combinations in any order, values within a combination in any order")


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    param([2, 3, 6, 7], 7, [[2, 2, 3], [7]], id="example-1"),
    param([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]], id="example-2"),
    param([2], 1, [], id="target-below-candidate"),
    param([2], 40, [[2] * 20], id="deep-reuse"),
    param([40], 40, [[40]], id="single-candidate-equals-target"),
    param([3], 40, [], id="not-divisible"),
    param([8, 3, 2], 7, [[2, 2, 3]], id="unsorted-input"),
    param(list(range(11, 41)), 1, [], id="target-one"),
    param(list(range(11, 41)), 11, [[11]], id="smallest-candidate"),
])
def test_examples_and_boundaries(candidates, target, expected):
    """Examples and edge cases: the two LeetCode examples plus targets below every candidate, deep reuse
    of one value, unsorted input, and candidates 11-40. Each combination may appear in any order,
    but only once."""
    check_case(candidates, target, expected)


def test_small_inputs_against_count_vectors():
    """Brute-force check: every set of 1-3 distinct values from 2-6 (passed in descending order) and every
    target 1-12, compared against enumerating how many copies of each value to use."""
    # Enumerate multiplicities, not the search paths used by a typical solver.
    for size in range(1, 4):
        for values in combinations(range(2, 7), size):
            for target in range(1, 13):
                expected = []
                for counts in product(*(range(target // v + 1) for v in values)):
                    if sum(v * c for v, c in zip(values, counts)) == target:
                        expected.append([v for v, c in zip(values, counts) for _ in range(c)])
                check_case(list(reversed(values)), target, expected)


def test_repeated_calls():
    """Edge case: one Solution instance answers ([2], 4) and then ([3], 4); the first result must still be
    [[2, 2]] and the second []."""
    solver = Solution()
    first = check(lambda: solver.combinationSum([2], 4), [[2, 2]], inputs={"candidates": [2], "target": 4})

    def valid(second):
        assert second == [], "the answer must be [] (3s cannot sum to 4)"
        assert first == [[2, 2]], f"the first call's result changed to {first!r} after this call"
        return True

    check(lambda: solver.combinationSum([3], 4), [], inputs={"candidates": [3], "target": 4}, valid=valid)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
