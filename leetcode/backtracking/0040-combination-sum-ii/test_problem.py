from itertools import combinations_with_replacement

import pytest

from problem import Solution


def check(candidates, target, expected):
    actual = Solution().combinationSum2(candidates[:], target)
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Duplicate combinations"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    ([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
    ([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]]),
    ([1], 2, []),
    ([1], 1, [[1]]),
    ([50], 30, []),
    ([1, 1, 1, 2, 2], 4, [[1, 1, 2], [2, 2]]),
    ([1] * 100, 30, [[1] * 30]),
    ([2] * 100, 29, []),
    ([50] * 100, 1, []),
    ([30], 30, [[30]]),
])
def test_examples_and_boundaries(candidates, target, expected):
    check(candidates, target, expected)


def test_small_multisets_against_index_subsets():
    for size in range(1, 6):
        for values in combinations_with_replacement(range(1, 5), size):
            by_sum = {}
            for mask in range(1 << size):
                chosen = tuple(values[i] for i in range(size) if mask & (1 << i))
                by_sum.setdefault(sum(chosen), set()).add(chosen)
            for target in range(1, 9):
                check(list(reversed(values)), target, by_sum.get(target, set()))


def test_repeated_calls():
    solver = Solution()
    first = solver.combinationSum2([1, 1], 2)
    assert solver.combinationSum2([1], 2) == []
    assert first == [[1, 1]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
