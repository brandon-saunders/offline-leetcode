from random import Random
from statistics import median
import pytest
from pytest import param

from problem import MedianFinder

hint = pytest.mark.hint


def test_example():
    """Examples: the LeetCode example. Add 1 and 2 (median 1.5), then add 3 (median 2.0). addNum returns None.

    - With an even count, the median is the average of the two middle values as a float: (1 + 2) / 2 = 1.5, not 1.
    - Keep a max-heap for the lower half (store negatives with heapq) and a min-heap for the upper half.
    - addNum must not return anything; the test checks `is None`.
    """
    stream = MedianFinder()
    assert stream.addNum(1) is None
    assert stream.addNum(2) is None
    assert stream.findMedian() == pytest.approx(1.5, abs=1e-5)
    assert stream.addNum(3) is None
    assert stream.findMedian() == pytest.approx(2.0, abs=1e-5)

@pytest.mark.parametrize("values", [
    param([-100000,100000], id="extremes", marks=hint("The median of -100000 and 100000 is 0.0; the sign of the negated max-heap must be undone.")),
    param([5]*20, id="all-equal", marks=hint("Twenty equal values: every prefix median is 5.")),
    param(list(range(100)), id="rising-0-99", marks=hint("Every new value lands in the upper half, so the heaps must rebalance after each add.")),
    param(list(range(100,-1,-1)), id="falling-100-0", marks=hint("Every new value lands in the lower half, the mirror of rising-0-99.")),
    param([100000,-100000,99999,-99999,0,-1,1], id="alternating-extremes", marks=hint("Values jump between the two halves; each must be routed to the right heap first.")),
])
def test_every_prefix(values):
    """Examples and edge cases: add values one by one and check findMedian after each add (twice, to
    catch side effects), against statistics.median of the prefix.

    - After each add, sizes must differ by at most 1, and every value in the lower heap must be <= every value in the upper heap.
    - Push to the lower heap first, then move its max to the upper heap, then rebalance. Skipping the move breaks the ordering on falling input.
    - findMedian must not pop from the heaps. Calling it twice must give the same answer.
    """
    stream = MedianFinder()
    for i, value in enumerate(values):
        assert stream.addNum(value) is None
        expected = median(values[:i+1])
        assert stream.findMedian() == pytest.approx(expected, abs=1e-5)
        assert stream.findMedian() == pytest.approx(expected, abs=1e-5)

def test_random_and_instance_isolation():
    """Brute-force check: 300 seeded random adds in -100,000 to 100,000, checking each median against
    statistics.median, while a second MedianFinder holding only 17 must still return 17.

    - Store the heaps on self in __init__. Class-level lists are shared between instances, so the second finder sees the first one's values.
    - Odd counts return the top of the larger heap. Pick the heap that is allowed to be bigger and keep it that way.
    """
    rng = Random(295)
    stream = MedianFinder()
    other = MedianFinder()
    other.addNum(17)
    values = []
    for _ in range(300):
        value = rng.randint(-100000, 100000)
        values.append(value)
        stream.addNum(value)
        assert stream.findMedian() == pytest.approx(median(values), abs=1e-5)
    assert other.findMedian() == 17

def test_operation_bound():
    """Performance: 49,999 adds of 0..49,998, then one findMedian; the answer is 24,999.

    - Two heaps make addNum O(log n). Inserting into a sorted list with list.insert or sorting on every call is O(n) or worse per add.
    - With an odd count, return the middle value itself, not an average with a neighbor.
    """
    stream = MedianFinder()
    for i in range(49999):
        stream.addNum(i)
    assert stream.findMedian() == 24999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
