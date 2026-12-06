from collections import Counter
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_case(points, k):
    expected = sorted(points,key=lambda p:p[0]*p[0]+p[1]*p[1])[:k]

    def valid(result):
        assert isinstance(result,list), "the answer must be a list"
        assert len(result) == k, f"the answer has {len(result)} points, not k = {k}"
        actual = Counter(tuple(p) for p in result)
        assert not (actual - Counter(tuple(p) for p in points)), "the answer contains points that are not in the input"
        assert actual == Counter(tuple(p) for p in expected), "the answer is not the k closest points"
        return True

    check(lambda: Solution().kClosest([p[:] for p in points],k), expected,
          inputs={"points": points, "k": k}, valid=valid, note="any order")

@pytest.mark.parametrize("points,k", [
    param([[1,3],[-2,2]],1, id="example-1"),
    param([[3,3],[5,-1],[-2,4]],2, id="example-2"),
    param([[0,0]],1, id="origin-only"),
    param([[10000,10000],[0,0],[-10000,-10000]],1, id="extremes"),
    param([[1,0],[-1,0],[9,9]],2, id="mirror-points"),
    param([[2,2],[2,2],[10,10]],2, id="duplicate-points"),
    param([[1,4],[-2,3],[0,0]],3, id="k-equals-n"),
])
def test_examples_and_edges(points, k):
    """Examples and edge cases: the two LeetCode examples plus the origin, extreme coordinates, mirrored
    points, duplicates, and k = n. Any order of the k closest points is accepted."""
    check_case(points,k)

def test_seeded_unique_distance_sets():
    """Brute-force check: 79 seeded sets of 1-79 points on the x axis with distinct distances, for k = 1,
    k = n, and about n / 2, compared against sorting by squared distance."""
    rng = Random(973)
    for size in range(1,80):
        # Distinct absolute x coordinates give distinct distances.
        xs = rng.sample(range(1,1000),size)
        points = [[x if rng.randrange(2) else -x,0] for x in xs]
        for k in {1,size,(size+1)//2}:
            check_case(points,k)

def test_maximum_point_count():
    """Performance: 10,000 points (i, 0) with k = 5,000; the answer is the points with i < 5,000."""
    check_case([[i,0] for i in range(10000)],5000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
