from random import Random
from statistics import median

import pytest
from pytest import param

from problem import MedianFinder
from testinfo import run_ops


def close(op, output, expected):
    """addNum must return None; medians match within 1e-5."""
    if expected is None:
        return output is None
    return output == pytest.approx(expected, abs=1e-5)


def test_example():
    """Examples: the LeetCode example. Add 1 and 2 (median 1.5), then add 3 (median 2.0). addNum returns None."""
    run_ops(
        MedianFinder,
        ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
        [[], [1], [2], [], [3], []],
        [None, None, None, 1.5, None, 2.0],
        compare=close,
    )

@pytest.mark.parametrize("values", [
    param([-100000,100000], id="extremes"),
    param([5]*20, id="all-equal"),
    param(list(range(100)), id="rising-0-99"),
    param(list(range(100,-1,-1)), id="falling-100-0"),
    param([100000,-100000,99999,-99999,0,-1,1], id="alternating-extremes"),
])
def test_every_prefix(values):
    """Examples and edge cases: add values one by one and check findMedian after each add (twice, to
    catch side effects), against statistics.median of the prefix."""
    ops, args, expected = ["MedianFinder"], [[]], [None]
    for i, value in enumerate(values):
        prefix_median = median(values[:i+1])
        ops += ["addNum", "findMedian", "findMedian"]
        args += [[value], [], []]
        expected += [None, prefix_median, prefix_median]
    run_ops(MedianFinder, ops, args, expected, compare=close)

def test_random_and_instance_isolation():
    """Brute-force check: 300 seeded random adds in -100,000 to 100,000, checking each median against
    statistics.median, while a second MedianFinder holding only 17 must still return 17."""

    class Pair:
        def __init__(self):
            self.stream, self.other = MedianFinder(), MedianFinder()

        def addNum(self, num):
            return self.stream.addNum(num)

        def findMedian(self):
            return self.stream.findMedian()

        def addNumOther(self, num):
            return self.other.addNum(num)

        def findMedianOther(self):
            return self.other.findMedian()

    rng = Random(295)
    ops, args, expected = ["Pair", "addNumOther"], [[], [17]], [None, None]
    values = []
    for _ in range(300):
        value = rng.randint(-100000, 100000)
        values.append(value)
        ops += ["addNum", "findMedian"]
        args += [[value], []]
        expected += [None, median(values)]
    ops.append("findMedianOther"), args.append([]), expected.append(17)
    run_ops(Pair, ops, args, expected, compare=close)

def test_operation_bound():
    """Performance: 49,999 adds of 0..49,998, then one findMedian; the answer is 24,999."""
    ops = ["MedianFinder"] + ["addNum"] * 49999 + ["findMedian"]
    args = [[]] + [[i] for i in range(49999)] + [[]]
    expected = [None] * 50000 + [24999]
    run_ops(MedianFinder, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
