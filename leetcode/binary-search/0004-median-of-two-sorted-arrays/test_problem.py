from itertools import combinations_with_replacement

import pytest

from problem import Solution


@pytest.mark.parametrize(('a', 'b', 'expected'), [
    ([1, 3], [2], 2.0), ([1, 2], [3, 4], 2.5),
    ([], [1], 1.0), ([2], [], 2.0), ([], [-2, -1], -1.5),
    ([0, 0], [0, 0], 0.0), ([-10**6], [10**6], 0.0),
    ([1], [2, 3, 4, 5, 6], 3.5), ([10], [1, 2, 3, 4], 3.0),
    ([1, 2, 3], [4, 5, 6, 7], 4.0),
])
def test_examples_and_boundaries(a, b, expected):
    assert Solution().findMedianSortedArrays(a[:], b[:]) == pytest.approx(expected)


def test_exhaustive_small_sorted_arrays():
    arrays = [list(x) for n in range(4) for x in combinations_with_replacement([-2, 0, 3], n)]
    for a in arrays:
        for b in arrays:
            merged = sorted(a + b)
            if not merged:
                continue
            size = len(merged)
            expected = (merged[(size - 1) // 2] + merged[size // 2]) / 2
            assert Solution().findMedianSortedArrays(a[:], b[:]) == expected


def test_maximum_lengths():
    assert Solution().findMedianSortedArrays(list(range(0, 2000, 2)), list(range(1, 2000, 2))) == 999.5


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
