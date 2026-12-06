from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_stones(stones, expected):
    check(lambda: Solution().lastStoneWeight(list(stones)), expected, inputs={"stones": list(stones)})


@pytest.mark.parametrize("stones,expected", [
    param([2,7,4,1,8,1],1, id="example-1"),
    param([1],1, id="example-2"),
    param([1000],1000, id="single-heavy"),
    param([2,2],0, id="equal-pair"),
    param([5,5,5],5, id="three-equal"),
    param([10,4,3],3, id="remainder-smashed-again"),
    param([8,3,2,1],2, id="chain-of-remainders"),
    param([1000]*30,0, id="30-equal"),
])
def test_examples_and_edges(stones, expected):
    """Examples and edge cases: the two LeetCode examples plus one stone, equal pairs, and chains where the
    remainder must be smashed again."""
    check_stones(stones, expected)

def smash_by_sorting(stones):
    work = list(stones)
    while len(work) >= 2:
        work.sort()
        largest = work.pop()
        other = work.pop()
        if largest > other:
            work.append(largest-other)
    return work[0] if work else 0

def test_small_weight_multisets():
    """Brute-force check: every list of 1-6 stones with weights 1-4, compared against re-sorting and
    smashing the two heaviest each round."""
    for size in range(1,7):
        for stones in product(range(1,5),repeat=size):
            check_stones(stones, smash_by_sorting(stones))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
