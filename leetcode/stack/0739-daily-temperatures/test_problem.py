from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('temperatures', 'expected'), [
    param([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0], id="example-1"),
    param([30,40,50,60], [1,1,1,0], id="example-2"),
    param([30,60,90], [1,1,0], id="example-3"),
    param([30], [0], id="single-day"),
    param([100,100,100], [0,0,0], id="all-equal"),
    param([70,70,71], [2,1,0], id="tie-then-warmer"),
    param([80,70,60,90], [3,2,1,0], id="decreasing-then-peak"),
    param([100,30,30,100], [0,2,1,0], id="equal-walls"),
])
def test_examples_equal_days_and_distances(temperatures, expected):
    """Examples and edge cases: the three LeetCode examples plus a single day, equal temperatures, and
    several days resolved by one warmer day."""
    check(lambda: Solution().dailyTemperatures(temperatures[:]), expected,
          inputs={"temperatures": temperatures})


def test_generated_against_forward_search():
    """Brute-force check: 350 random lists of length 1-70 with temperatures 30-100 (seed 739), compared
    against a forward scan from each day to the first warmer one."""
    rng = Random(739)
    solver = Solution()
    for _ in range(350):
        values = [rng.randint(30, 100) for _ in range(rng.randint(1, 70))]
        expected = [next((j - i for j in range(i + 1, len(values)) if values[j] > value), 0)
                    for i, value in enumerate(values)]
        check(lambda: solver.dailyTemperatures(values[:]), expected, inputs={"temperatures": values})


def test_maximum_length():
    """Performance: 100,000 days at 100 (all answers 0), then 99,999 days at 30 followed by one 100."""
    solver = Solution()
    for temperatures, expected in [
        ([100] * 100000, [0] * 100000),
        ([30] * 99999 + [100], list(range(99999, 0, -1)) + [0]),
    ]:
        check(lambda: solver.dailyTemperatures(temperatures), expected, inputs={"temperatures": temperatures})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
