from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('temperatures', 'expected'), [
    ([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0]),
    ([30,40,50,60], [1,1,1,0]), ([30,60,90], [1,1,0]),
    ([30], [0]), ([100,100,100], [0,0,0]),
    ([70,70,71], [2,1,0]), ([80,70,60,90], [3,2,1,0]),
    ([100,30,30,100], [0,2,1,0]),
])
def test_examples_equal_days_and_distances(temperatures, expected):
    assert Solution().dailyTemperatures(temperatures[:]) == expected


def test_generated_against_forward_search():
    rng = Random(739)
    solver = Solution()
    for _ in range(350):
        values = [rng.randint(30, 100) for _ in range(rng.randint(1, 70))]
        expected = [next((j - i for j in range(i + 1, len(values)) if values[j] > value), 0)
                    for i, value in enumerate(values)]
        assert solver.dailyTemperatures(values[:]) == expected, values


def test_maximum_length():
    solver = Solution()
    assert solver.dailyTemperatures([100] * 100000) == [0] * 100000
    expected = list(range(99999, 0, -1)) + [0]
    assert solver.dailyTemperatures([30] * 99999 + [100]) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
