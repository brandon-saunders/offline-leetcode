from itertools import combinations_with_replacement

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

    check(lambda: Solution().combinationSum2(candidates[:], target), [list(row) for row in sorted(wanted)],
          inputs={"candidates": candidates, "target": target}, valid=valid,
          note="combinations in any order, values within a combination in any order")


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    param([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]], id="example-1"),
    param([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]], id="example-2"),
    param([1], 2, [], id="no-reuse"),
    param([1], 1, [[1]], id="single-match"),
    param([50], 30, [], id="candidate-too-large"),
    param([1, 1, 1, 2, 2], 4, [[1, 1, 2], [2, 2]], id="duplicate-values"),
    param([1] * 100, 30, [[1] * 30], id="hundred-ones"),
    param([2] * 100, 29, [], id="odd-target-all-twos"),
    param([50] * 100, 1, [], id="all-too-large"),
    param([30], 30, [[30]], id="max-target-single"),
])
def test_examples_and_boundaries(candidates, target, expected):
    """Examples and edge cases: the two LeetCode examples plus no-reuse cases, repeated values, and
    100 equal candidates. Each combination may appear in any order, but only once."""
    check_case(candidates, target, expected)


def test_small_multisets_against_index_subsets():
    """Brute-force check: every multiset of 1-5 values from 1-4 (passed in descending order) and every
    target 1-8, compared against all index subsets grouped by sum."""
    for size in range(1, 6):
        for values in combinations_with_replacement(range(1, 5), size):
            by_sum = {}
            for mask in range(1 << size):
                chosen = tuple(values[i] for i in range(size) if mask & (1 << i))
                by_sum.setdefault(sum(chosen), set()).add(chosen)
            for target in range(1, 9):
                check_case(list(reversed(values)), target, by_sum.get(target, set()))


def test_repeated_calls():
    """Edge case: one Solution instance answers ([1, 1], 2) and then ([1], 2); the first result must still
    be [[1, 1]] and the second []."""
    solver = Solution()
    first = check(lambda: solver.combinationSum2([1, 1], 2), [[1, 1]], inputs={"candidates": [1, 1], "target": 2})

    def valid(second):
        assert second == [], "the answer must be [] (a single 1 cannot make 2)"
        assert first == [[1, 1]], f"the first call's result changed to {first!r} after this call"
        return True

    check(lambda: solver.combinationSum2([1], 2), [], inputs={"candidates": [1], "target": 2}, valid=valid)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
