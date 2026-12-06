from random import Random

from problem import MinStack
from testinfo import run_ops


def test_official_operation_sequence():
    """Examples: the LeetCode sequence push(-2), push(0), push(-3), getMin() -> -3, pop(), top() -> 0,
    getMin() -> -2. push and pop return None."""
    run_ops(
        MinStack,
        ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
        [[], [-2], [0], [-3], [], [], [], []],
        [None, None, None, None, -3, None, 0, -2],
    )


def test_duplicate_minima_and_reuse():
    """Edge cases: push 2**31 - 1, -2**31, -2**31, 0, then pop down one by one. The minimum stays -2**31
    until both copies are gone, then becomes 2**31 - 1. The emptied stack is reused, and a second MinStack
    must not share data."""
    run_ops(
        MinStack,
        ["MinStack", "push", "push", "push", "push", "getMin", "pop", "pop", "getMin", "pop", "getMin",
         "pop", "push", "top", "getMin"],
        [[], [2147483647], [-2147483648], [-2147483648], [0], [], [], [], [], [], [], [], [7], [], []],
        [None, None, None, None, None, -2147483648, None, None, -2147483648, None, 2147483647, None, None, 7, 7],
    )
    run_ops(MinStack, ["MinStack", "push", "getMin"], [[], [-1], []], [None, None, -1])


def test_two_stacks_do_not_share_data():
    """Edge case: two MinStack objects alive at once. Pushing onto one must not change the other."""

    class Pair:
        def __init__(self):
            self.first, self.second = MinStack(), MinStack()

        def pushFirst(self, value):
            return self.first.push(value)

        def pushSecond(self, value):
            return self.second.push(value)

        def getMinFirst(self):
            return self.first.getMin()

        def getMinSecond(self):
            return self.second.getMin()

    run_ops(
        Pair,
        ["Pair", "pushFirst", "pushSecond", "getMinFirst", "getMinSecond"],
        [[], [7], [-1], [], []],
        [None, None, None, 7, -1],
    )


def test_seeded_operations_against_list():
    """Brute-force check: 10,000 random pushes and pops (values include -2**31, 2**31 - 1, and repeats),
    with top and getMin compared against a plain list after each step."""
    rng = Random(155)
    values = []
    ops, args, expected = ["MinStack"], [[]], [None]
    for _ in range(10000):
        if not values or rng.random() < 0.6:
            value = rng.choice([-2147483648, 2147483647, -2, 0, 2, rng.randint(-100, 100)])
            values.append(value)
            ops.append("push"), args.append([value]), expected.append(None)
        else:
            values.pop()
            ops.append("pop"), args.append([]), expected.append(None)
        if values:
            ops += ["top", "getMin"]
            args += [[], []]
            expected += [values[-1], min(values)]
    run_ops(MinStack, ops, args, expected)


def test_many_minimum_queries():
    """Performance: push 0..9999, call getMin 10,000 times (always 0), then pop everything."""
    ops = ["MinStack"] + ["push"] * 10000 + ["getMin"] * 10000 + ["pop"] * 10000
    args = [[]] + [[value] for value in range(10000)] + [[]] * 20000
    expected = [None] * 10001 + [0] * 10000 + [None] * 10000
    run_ops(MinStack, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
