from collections import Counter
from random import Random
import pytest

from problem import Solution

def check(points, k):
    result = Solution().kClosest([p[:] for p in points],k)
    assert isinstance(result,list)
    assert len(result) == k
    actual = Counter(tuple(p) for p in result)
    assert not (actual - Counter(tuple(p) for p in points))
    expected = sorted(points,key=lambda p:p[0]*p[0]+p[1]*p[1])[:k]
    assert actual == Counter(tuple(p) for p in expected)

@pytest.mark.parametrize("points,k", [
    ([[1,3],[-2,2]],1), ([[3,3],[5,-1],[-2,4]],2),
    ([[0,0]],1), ([[10000,10000],[0,0],[-10000,-10000]],1),
    ([[1,0],[-1,0],[9,9]],2), ([[2,2],[2,2],[10,10]],2),
    ([[1,4],[-2,3],[0,0]],3),
])
def test_examples_and_edges(points, k):
    check(points,k)

def test_seeded_unique_distance_sets():
    rng = Random(973)
    for size in range(1,80):
        # Distinct absolute x coordinates give distinct distances.
        xs = rng.sample(range(1,1000),size)
        points = [[x if rng.randrange(2) else -x,0] for x in xs]
        for k in {1,size,(size+1)//2}:
            check(points,k)

def test_maximum_point_count():
    check([[i,0] for i in range(10000)],5000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
