from random import Random
from statistics import median
import pytest

from problem import MedianFinder

def test_example():
    stream = MedianFinder()
    assert stream.addNum(1) is None
    assert stream.addNum(2) is None
    assert stream.findMedian() == pytest.approx(1.5, abs=1e-5)
    assert stream.addNum(3) is None
    assert stream.findMedian() == pytest.approx(2.0, abs=1e-5)

@pytest.mark.parametrize("values", [
    [-100000,100000], [5]*20, list(range(100)), list(range(100,-1,-1)),
    [100000,-100000,99999,-99999,0,-1,1],
])
def test_every_prefix(values):
    stream = MedianFinder()
    for i, value in enumerate(values):
        assert stream.addNum(value) is None
        expected = median(values[:i+1])
        assert stream.findMedian() == pytest.approx(expected, abs=1e-5)
        assert stream.findMedian() == pytest.approx(expected, abs=1e-5)

def test_random_and_instance_isolation():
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
    stream = MedianFinder()
    for i in range(49999):
        stream.addNum(i)
    assert stream.findMedian() == 24999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
