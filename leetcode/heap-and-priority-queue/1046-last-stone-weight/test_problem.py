from itertools import product
import pytest

from problem import Solution

@pytest.mark.parametrize("stones,expected", [
    ([2,7,4,1,8,1],1), ([1],1), ([1000],1000), ([2,2],0),
    ([5,5,5],5), ([10,4,3],3), ([8,3,2,1],2), ([1000]*30,0),
])
def test_examples_and_edges(stones, expected):
    assert Solution().lastStoneWeight(stones[:]) == expected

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
    for size in range(1,7):
        for stones in product(range(1,5),repeat=size):
            assert Solution().lastStoneWeight(list(stones)) == smash_by_sorting(stones)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
