from collections import Counter
from random import Random
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(points, k):
    result = Solution().kClosest([p[:] for p in points],k)
    assert isinstance(result,list)
    assert len(result) == k
    actual = Counter(tuple(p) for p in result)
    assert not (actual - Counter(tuple(p) for p in points))
    expected = sorted(points,key=lambda p:p[0]*p[0]+p[1]*p[1])[:k]
    assert actual == Counter(tuple(p) for p in expected)

@pytest.mark.parametrize("points,k", [
    param([[1,3],[-2,2]],1, id="example-1"),
    param([[3,3],[5,-1],[-2,4]],2, id="example-2"),
    param([[0,0]],1, id="origin-only", marks=hint("One point at the origin, distance 0.")),
    param([[10000,10000],[0,0],[-10000,-10000]],1, id="extremes", marks=hint("The origin is closest; the far corners tie at 2 * 10^8.")),
    param([[1,0],[-1,0],[9,9]],2, id="mirror-points", marks=hint("(1,0) and (-1,0) tie at distance 1. Negative x must be squared, not used as is.")),
    param([[2,2],[2,2],[10,10]],2, id="duplicate-points", marks=hint("Duplicate points must both appear; do not deduplicate.")),
    param([[1,4],[-2,3],[0,0]],3, id="k-equals-n", marks=hint("k equals the number of points, so return all of them.")),
])
def test_examples_and_edges(points, k):
    """Examples and edge cases: the two LeetCode examples plus the origin, extreme coordinates, mirrored
    points, duplicates, and k = n. Any order of the k closest points is accepted.

    - Compare x*x + y*y. Using abs(x) + abs(y) or skipping the square of a negative coordinate ranks points wrong.
    - With a size-k max-heap, push (-dist, x, y) and pop when the size exceeds k. Pushing +dist keeps the farthest points.
    - Return exactly k points as [x, y] lists taken from the input.
    """
    check(points,k)

def test_seeded_unique_distance_sets():
    """Brute-force check: 79 seeded sets of 1-79 points on the x axis with distinct distances, for k = 1,
    k = n, and about n / 2, compared against sorting by squared distance.

    - Half the points have negative x. Distance must not depend on the sign.
    - k = n must return every point; an off-by-one in a heap or quickselect drops one.
    """
    rng = Random(973)
    for size in range(1,80):
        # Distinct absolute x coordinates give distinct distances.
        xs = rng.sample(range(1,1000),size)
        points = [[x if rng.randrange(2) else -x,0] for x in xs]
        for k in {1,size,(size+1)//2}:
            check(points,k)

def test_maximum_point_count():
    """Performance: 10,000 points (i, 0) with k = 5,000; the answer is the points with i < 5,000.

    - A size-k heap is O(n log k) and sorting is O(n log n); both pass. Repeatedly scanning for the minimum is O(n k) and slow.
    - Return k points, not k - 1 or k + 1.
    """
    check([[i,0] for i in range(10000)],5000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
