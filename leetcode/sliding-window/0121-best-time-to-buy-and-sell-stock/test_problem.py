from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(([7, 1, 5, 3, 6, 4],), 5), (([7, 6, 4, 3, 1],), 0), (([4],), 0), (([2, 2, 2],), 0), (([0, 10000],), 10000), (([3, 8, 1, 7],), 6), (([10, 1],), 0), (([1, 2, 1, 2],), 1)])
def test_examples_and_boundaries(args, expected):
    result = Solution().maxProfit(*deepcopy(args))
    assert result == expected


def oracle(prices):
    return max([0] + [prices[j] - prices[i] for i in range(len(prices))
                      for j in range(i + 1, len(prices))])


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    rng = Random(seed)
    args = ([rng.randint(0, 20) for _ in range(rng.randint(1, 20))],)
    expected = oracle(*args)
    result = Solution().maxProfit(*deepcopy(args))
    assert result == expected


def test_large_structure():
    assert Solution().maxProfit([10_000] * 99_998 + [0, 10_000]) == 10_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
