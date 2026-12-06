from random import Random

from problem import MinStack


def test_official_operation_sequence():
    """Examples: the LeetCode sequence push(-2), push(0), push(-3), getMin() -> -3, pop(), top() -> 0,
    getMin() -> -2. push and pop return None.

    - After popping -3, getMin must go back to -2. Store the minimum at each depth, e.g. (value, min so far) pairs, so pop restores it.
    - A single self.min variable cannot recover the old minimum after a pop.
    - top returns the last pushed value, not the minimum.
    """
    stack = MinStack()
    assert stack.push(-2) is None
    assert stack.push(0) is None
    assert stack.push(-3) is None
    assert stack.getMin() == -3
    assert stack.pop() is None
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_duplicate_minima_and_reuse():
    """Edge cases: push 2**31 - 1, -2**31, -2**31, 0, then pop down one by one. The minimum stays -2**31
    until both copies are gone, then becomes 2**31 - 1. The emptied stack is reused, and a second MinStack
    must not share data.

    - With a separate min stack, push onto it when val <= current min (not <), or popping one duplicate loses the minimum.
    - Keep the stack on self in __init__, not as a class attribute, or two MinStack objects share entries.
    - A single self.min that pop never updates keeps returning -2**31, even after the stack is emptied and 7 is pushed.
    """
    stack = MinStack()
    for value in [2147483647, -2147483648, -2147483648, 0]:
        assert stack.push(value) is None
    assert stack.getMin() == -2147483648
    stack.pop()
    stack.pop()
    assert stack.getMin() == -2147483648
    stack.pop()
    assert stack.getMin() == 2147483647
    stack.pop()
    stack.push(7)
    assert stack.top() == stack.getMin() == 7
    other = MinStack()
    other.push(-1)
    assert other.getMin() == -1
    assert stack.getMin() == 7


def test_seeded_operations_against_list():
    """Brute-force check: 10,000 random pushes and pops (values include -2**31, 2**31 - 1, and repeats),
    with top and getMin compared against a plain list after each step.

    - Duplicate minimums are common here. If getMin is too high after a pop, a duplicate minimum was not recorded.
    - Pop must remove the matching entry from every structure you keep (main stack and min stack).
    - If getMin is too low, the minimum was not restored after its value was popped.
    """
    rng = Random(155)
    stack = MinStack()
    values = []
    for _ in range(10000):
        if not values or rng.random() < 0.6:
            value = rng.choice([-2147483648, 2147483647, -2, 0, 2, rng.randint(-100, 100)])
            values.append(value)
            assert stack.push(value) is None
        else:
            values.pop()
            assert stack.pop() is None
        if values:
            assert stack.top() == values[-1]
            assert stack.getMin() == min(values)


def test_many_minimum_queries():
    """Performance: push 0..9999, call getMin 10,000 times (always 0), then pop everything.

    - Computing min(self.stack) in getMin is O(n), 100 million steps here. Store the running minimum with each entry.
    - Sorting or rebuilding a heap on each push or pop is too slow.
    """
    stack = MinStack()
    for value in range(10000):
        stack.push(value)
    for _ in range(10000):
        assert stack.getMin() == 0
    for value in range(9999, -1, -1):
        assert stack.pop() is None


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
