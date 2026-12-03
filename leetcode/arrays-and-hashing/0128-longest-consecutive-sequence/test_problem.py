from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([100, 4, 200, 1, 3, 2], 4), ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([1, 0, 1, 2], 3), ([], 0), ([5], 1), ([2, 2, 2], 1),
    ([-3, -1, -2, 0, 2], 4), ([1, 3, 5], 1), ([-10**9, 10**9], 1),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().longestConsecutive(nums[:]) == expected


def test_generated_against_sorted_runs():
    rng = Random(128)
    for _ in range(200):
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(100))]
        ordered = sorted(set(nums))
        best = current = 0
        for i, value in enumerate(ordered):
            current = current + 1 if i and value == ordered[i - 1] + 1 else 1
            best = max(best, current)
        assert Solution().longestConsecutive(nums) == best


def test_long_run_and_duplicate_starts():
    assert Solution().longestConsecutive(list(range(99999, -1, -1))) == 100000
    nums = [0] * 50000 + list(range(50000))
    assert Solution().longestConsecutive(nums) == 50000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
