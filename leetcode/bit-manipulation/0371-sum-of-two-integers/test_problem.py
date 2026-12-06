import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        param(1, 2, 3, id="example-1"),
        param(2, 3, 5, id="example-2"),
        param(0, 0, 0, id="zeros", marks=hint("No bits set, so the carry loop must not run.")),
        param(-1, 1, 0, id="cancel-to-zero", marks=hint("-1 is all ones; adding 1 carries through every bit. Without a 32-bit mask the carry never dies in Python.")),
        param(-1, -1, -2, id="both-minus-one", marks=hint("The 32-bit result 0xFFFFFFFE has the sign bit set and must be decoded to -2.")),
        param(-1000, -1000, -2000, id="both-negative", marks=hint("Two negatives give a negative result; decode with ~(x ^ 0xFFFFFFFF).")),
        param(1000, 1000, 2000, id="both-positive-max", marks=hint("The largest positive sum, 2000; the sign bit stays clear.")),
        param(-1000, 1000, 0, id="opposites", marks=hint("Opposite values cancel to 0 after carries ripple through all 32 bits.")),
        param(511, 1, 512, id="carry-chain", marks=hint("511 is nine 1 bits; adding 1 carries through all of them.")),
        param(1000, -1, 999, id="minus-one", marks=hint("Adding -1 is a subtraction; the result is positive, so no sign decoding.")),
        param(-999, 1, -998, id="negative-plus-one", marks=hint("The result stays negative and must be decoded from 32 bits.")),
    ],
)
def test_examples_and_carries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus zeros, carry chains, and mixed-sign sums in
    [-2000, 2000].

    - Python ints are unbounded, so with a negative operand the carry loop runs forever. Mask a, b, and the carry with 0xFFFFFFFF each step.
    - After the loop, if the result is above 0x7FFFFFFF it is negative: return ~(result ^ 0xFFFFFFFF).
    - Sum without carry is a ^ b; the carry is (a & b) << 1. Swapping & and ^ gives wrong sums.
    """
    assert Solution().getSum(a, b) == expected


def test_small_and_seeded_sums():
    """Brute-force check: every pair in [-25, 25] plus 500 random pairs in [-1000, 1000], compared against
    a + b. The Message line shows (a, b).

    - Negative results need the 32-bit sign decoding; positive results must be returned as is.
    - Keep the masking inside the loop; masking only at the end does not stop the infinite loop on negative inputs.
    """
    rng = random.Random(371)
    cases = [(a, b) for a in range(-25, 26) for b in range(-25, 26)]
    cases += [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(500)]
    solve = Solution().getSum
    for a, b in cases:
        assert solve(a, b) == a + b, (a, b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
