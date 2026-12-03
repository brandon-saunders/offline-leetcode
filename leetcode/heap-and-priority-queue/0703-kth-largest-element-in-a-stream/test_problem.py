from random import Random
import pytest

from problem import KthLargest

@pytest.mark.parametrize("k,initial,added,expected", [
    (3,[4,5,8,2],[3,5,10,9,4],[4,5,5,8,8]),
    (4,[7,7,7,7,8,3],[2,10,9,9],[7,7,7,8]),
    (1,[],[-10000,10000,0],[-10000,10000,10000]),
    (3,[-5,-4],[-3,-10,-2],[-5,-5,-4]),
    (1,[3],[2,4,4],[3,4,4]),
])
def test_examples_and_edges(k, initial, added, expected):
    stream = KthLargest(k, initial[:])
    assert [stream.add(value) for value in added] == expected

def test_seeded_streams():
    rng = Random(703)
    for _ in range(70):
        initial = [rng.randint(-20,20) for _ in range(rng.randrange(30))]
        k = rng.randint(1,len(initial)+1)
        seen = initial[:]
        stream = KthLargest(k, initial[:])
        for _ in range(60):
            value = rng.randint(-20,20)
            seen.append(value)
            assert stream.add(value) == sorted(seen,reverse=True)[k-1]

def test_independent_instances():
    first = KthLargest(1,[1])
    second = KthLargest(1,[20])
    assert first.add(5) == 5
    assert second.add(2) == 20

def test_maximum_stream():
    stream = KthLargest(10001, [0]*10000)
    for i in range(10000):
        assert stream.add(10000) == 0


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
