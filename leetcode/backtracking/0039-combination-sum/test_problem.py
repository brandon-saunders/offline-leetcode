from itertools import combinations, product

import pytest

from problem import Solution


def check(candidates, target, expected):
    actual = Solution().combinationSum(candidates[:], target)
    assert isinstance(actual, list)
    assert all(isinstance(row, list) for row in actual)
    normalized = [tuple(sorted(row)) for row in actual]
    assert len(normalized) == len(set(normalized)), "Duplicate combinations"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}


@pytest.mark.parametrize(("candidates", "target", "expected"), [
    ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
    ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    ([2], 1, []),
    ([2], 40, [[2] * 20]),
    ([40], 40, [[40]]),
    ([3], 40, []),
    ([8, 3, 2], 7, [[2, 2, 3]]),
    (list(range(11, 41)), 1, []),
    (list(range(11, 41)), 11, [[11]]),
])
def test_examples_and_boundaries(candidates, target, expected):
    check(candidates, target, expected)


def test_small_inputs_against_count_vectors():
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
    solver = Solution()
    first = solver.combinationSum([2], 4)
    assert solver.combinationSum([3], 4) == []
    assert first == [[2, 2]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
