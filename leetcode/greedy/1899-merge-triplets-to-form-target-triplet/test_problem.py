from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('triplets', 'target', 'expected'), [
    param([[2,5,3],[1,8,4],[1,7,5]], [2,7,5], True, id="example-1"),
    param([[3,4,5],[4,5,6]], [3,2,5], False, id="example-2"),
    param([[2,5,3],[2,3,4],[1,2,5],[5,2,3]], [5,5,5], True, id="example-3"),
    param([[1,1,1]], [1,1,1], True, id="single-exact", marks=hint("The only triplet already equals the target; no merge is needed.")),
    param([[1,1,1]], [2,2,2], False, id="single-too-small", marks=hint("Merging takes maxes, so values can never grow past the largest input.")),
    param([[2,3,1],[3,2,1],[1,1,2]], [2,2,2], False, id="overshoot-blocks", marks=hint("The triplets with a 2 in slots 0 and 1 also have a 3, so they are unusable.")),
    param([[2,1,1],[1,2,1],[1,1,2]], [2,2,2], True, id="one-slot-each", marks=hint("Each triplet supplies one slot of the target and none exceeds it.")),
    param([[1000,1000,1000],[1,1,1]], [1,1,1], True, id="skip-large", marks=hint("Skip the triplet that exceeds the target and use [1,1,1].")),
    param([[999,999,999]] * 100000, [1000,1000,1000], False, id="100000-too-small", marks=hint("No value reaches 1000. Trying subsets is exponential; one pass is O(n).")),
])
def test_examples_and_boundaries(triplets, target, expected):
    """Examples and edge cases: the three LeetCode examples plus a single triplet, triplets that overshoot
    the target, slots supplied by different triplets, and 100,000 triplets. The result must be a bool.

    - Skip any triplet with a value greater than the target in any slot. Merging it would push that slot past the target.
    - From the rest, record which slots match the target exactly. Return True only when all three slots are matched.
    - Do not require one triplet to match everything; the slots can come from different triplets.
    """
    assert Solution().mergeTriplets([t[:] for t in triplets], target[:]) is expected


@pytest.mark.parametrize('seed', range(160))
def test_against_all_nonempty_subsets(seed):
    """Brute-force check: 160 random sets of 1-8 triplets with values 1-4 and a random target, compared
    against merging every non-empty subset.

    - The Message line shows triplets and target. Paste them into the -d block to trace the case.
    - The skip test is t[j] > target[j] for any j; checking only one slot lets a bad triplet through.
    - Return the bool True or False; the test uses `is`.
    """
    rng = Random(seed)
    triplets = [[rng.randint(1,4) for _ in range(3)] for _ in range(rng.randint(1,8))]
    target = [rng.randint(1,4) for _ in range(3)]
    expected = False
    for mask in range(1, 1 << len(triplets)):
        subset = [t for i, t in enumerate(triplets) if mask & (1 << i)]
        result = [max(t[j] for t in subset) for j in range(3)]
        if result == target:
            expected = True
            break
    assert Solution().mergeTriplets([t[:] for t in triplets], target[:]) is expected, f"triplets={triplets}, target={target}"


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
