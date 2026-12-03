from random import Random
import pytest

from problem import Solution

@pytest.mark.parametrize("nums,k,expected", [
    ([3,2,1,5,6,4],2,5), ([3,2,3,1,2,4,5,5,6],4,4),
    ([7],1,7), ([-10000,10000],1,10000), ([-10000,10000],2,-10000),
    ([5,5,5,1],3,5), ([-8,-2,-5,-2],3,-5),
])
def test_examples_and_edges(nums, k, expected):
    assert Solution().findKthLargest(nums[:], k) == expected

def test_seeded_ranks():
    rng = Random(215)
    for size in range(1, 55):
        values = [rng.randrange(-12,13) for _ in range(size)]
        for k in {1, size, (size+1)//2}:
            assert Solution().findKthLargest(values[:], k) == sorted(values, reverse=True)[k-1]

def test_maximum_length():
    assert Solution().findKthLargest([10000] * 50000 + [-10000] * 50000, 50001) == -10000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
