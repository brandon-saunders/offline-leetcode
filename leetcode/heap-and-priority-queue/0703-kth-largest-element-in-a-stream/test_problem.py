from random import Random
import pytest
from pytest import param

from problem import KthLargest

hint = pytest.mark.hint


@pytest.mark.parametrize("k,initial,added,expected", [
    param(3,[4,5,8,2],[3,5,10,9,4],[4,5,5,8,8], id="example-1"),
    param(4,[7,7,7,7,8,3],[2,10,9,9],[7,7,7,8], id="example-2"),
    param(1,[],[-10000,10000,0],[-10000,10000,10000], id="empty-initial", marks=hint("The stream starts empty; the first add becomes the 1st largest.")),
    param(3,[-5,-4],[-3,-10,-2],[-5,-5,-4], id="fewer-than-k-initial", marks=hint("Only 2 initial values for k = 3. The first add fills the heap; -10 then does not change the 3rd largest.")),
    param(1,[3],[2,4,4],[3,4,4], id="k-is-1", marks=hint("k = 1 tracks the maximum; a smaller add leaves it at 3.")),
])
def test_examples_and_edges(k, initial, added, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty initial list, fewer than k initial
    values, and k = 1. The list shows what each add returns.

    - Keep a min-heap of the k largest values seen. On add, push, then pop while the size is above k, and return heap[0].
    - The constructor must also trim the initial list down to k values, or heap[0] is too small.
    - When the heap has fewer than k values, push without popping.
    """
    stream = KthLargest(k, initial[:])
    assert [stream.add(value) for value in added] == expected

def test_seeded_streams():
    """Brute-force check: 70 seeded streams with 0-29 initial values and 60 adds in -20 to 20, k up to
    len(initial) + 1, compared against sorting everything seen. The Message line shows k, the initial
    list, and the values added so far.

    - k can be one more than the initial size, so the first add must not pop.
    - Many duplicates appear; keep every copy in the heap, not a set.
    """
    rng = Random(703)
    for _ in range(70):
        initial = [rng.randint(-20,20) for _ in range(rng.randrange(30))]
        k = rng.randint(1,len(initial)+1)
        seen = initial[:]
        stream = KthLargest(k, initial[:])
        for _ in range(60):
            value = rng.randint(-20,20)
            seen.append(value)
            assert stream.add(value) == sorted(seen,reverse=True)[k-1], repr((k, initial, seen[len(initial):]))

def test_independent_instances():
    """Edge case: two KthLargest objects with k = 1, one starting with [1] and one with [20]; each must
    keep its own values.

    - Store the heap and k on self in __init__. A class-level list is shared, so the second stream sees 5 from the first.
    - Copy or heapify the given list for this instance only.
    """
    first = KthLargest(1,[1])
    second = KthLargest(1,[20])
    assert first.add(5) == 5
    assert second.add(2) == 20

def test_maximum_stream():
    """Performance: k = 10,001 with 10,000 zeros, then 10,000 adds of 10,000; every add returns 0.

    - Each add must be O(log k). Sorting the whole list on every add is O(n log n) per call and times out.
    - The heap must hold k values. Popping down to k - 1 returns 10,000 instead of 0.
    """
    stream = KthLargest(10001, [0]*10000)
    for i in range(10000):
        assert stream.add(10000) == 0


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
