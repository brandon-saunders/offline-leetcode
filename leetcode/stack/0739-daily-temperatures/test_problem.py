from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('temperatures', 'expected'), [
    param([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0], id="example-1"),
    param([30,40,50,60], [1,1,1,0], id="example-2"),
    param([30,60,90], [1,1,0], id="example-3"),
    param([30], [0], id="single-day", marks=hint("One day has no later day, so its answer is 0.")),
    param([100,100,100], [0,0,0], id="all-equal", marks=hint("An equal temperature is not warmer, so every answer is 0.")),
    param([70,70,71], [2,1,0], id="tie-then-warmer", marks=hint("The first 70 skips the second 70 (equal, not warmer) and waits 2 days for 71.")),
    param([80,70,60,90], [3,2,1,0], id="decreasing-then-peak", marks=hint("Three days wait on the stack and the 90 resolves all of them, each with its own distance.")),
    param([100,30,30,100], [0,2,1,0], id="equal-walls", marks=hint("The first 100 never finds a warmer day, since the last 100 is only equal; it stays 0.")),
])
def test_examples_equal_days_and_distances(temperatures, expected):
    """Examples and edge cases: the three LeetCode examples plus a single day, equal temperatures, and
    several days resolved by one warmer day.

    - Store day indices on the stack and record answer[prev] = i - prev. Storing temperatures loses the distance.
    - Pop only while temperatures[top] < current, strictly. An equal temperature is not warmer.
    - Days left on the stack at the end keep 0; start the answer list as all zeros.
    """
    assert Solution().dailyTemperatures(temperatures[:]) == expected


def test_generated_against_forward_search():
    """Brute-force check: 350 random lists of length 1-70 with temperatures 30-100 (seed 739), compared
    against a forward scan from each day to the first warmer one. The Message line shows the list.

    - Run the failing list in the -d debug block and compare each day with the forward scan.
    - Use a while loop when popping. Popping once per day leaves older cooler days unresolved.
    - Check < versus <= when popping; ties are the most common mismatch.
    """
    rng = Random(739)
    solver = Solution()
    for _ in range(350):
        values = [rng.randint(30, 100) for _ in range(rng.randint(1, 70))]
        expected = [next((j - i for j in range(i + 1, len(values)) if values[j] > value), 0)
                    for i, value in enumerate(values)]
        assert solver.dailyTemperatures(values[:]) == expected, values


def test_maximum_length():
    """Performance: 100,000 days at 100 (all answers 0), then 99,999 days at 30 followed by one 100.

    - Scanning forward from every day is O(n^2), about 5 * 10^9 steps here. The monotonic stack is O(n).
    - In the second input all 99,999 days wait on the stack and the last day resolves them in one pass of pops.
    """
    solver = Solution()
    assert solver.dailyTemperatures([100] * 100000) == [0] * 100000
    expected = list(range(99999, 0, -1)) + [0]
    assert solver.dailyTemperatures([30] * 99999 + [100]) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
