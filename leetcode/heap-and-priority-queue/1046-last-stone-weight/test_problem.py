from itertools import product
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("stones,expected", [
    param([2,7,4,1,8,1],1, id="example-1"),
    param([1],1, id="example-2"),
    param([1000],1000, id="single-heavy", marks=hint("One stone is never smashed; return its weight.")),
    param([2,2],0, id="equal-pair", marks=hint("Equal stones destroy each other and nothing is left, so return 0.")),
    param([5,5,5],5, id="three-equal", marks=hint("Two 5s cancel and the third 5 is left.")),
    param([10,4,3],3, id="remainder-smashed-again", marks=hint("10 - 4 = 6 goes back in, then 6 - 3 = 3.")),
    param([8,3,2,1],2, id="chain-of-remainders", marks=hint("8 - 3 = 5, 5 - 2 = 3, 3 - 1 = 2. Each remainder must be pushed back.")),
    param([1000]*30,0, id="30-equal", marks=hint("An even number of equal stones all cancel, so return 0.")),
])
def test_examples_and_edges(stones, expected):
    """Examples and edge cases: the two LeetCode examples plus one stone, equal pairs, and chains where the
    remainder must be smashed again.

    - Use a max-heap (push negatives with heapq). Pop the two heaviest each turn and push back y - x only when it is nonzero.
    - Return 0 when the heap is empty at the end, and the last stone's weight otherwise.
    - With negated values, flip the sign back before returning, or the answer comes out negative.
    """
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
    """Brute-force check: every list of 1-6 stones with weights 1-4, compared against re-sorting and
    smashing the two heaviest each round. The Message line shows the stones.

    - Always smash the two heaviest. Smashing in input order or the two lightest gives a different result.
    - Push the remainder back into the heap so it can be chosen again right away.
    """
    for size in range(1,7):
        for stones in product(range(1,5),repeat=size):
            assert Solution().lastStoneWeight(list(stones)) == smash_by_sorting(stones), repr(stones)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
