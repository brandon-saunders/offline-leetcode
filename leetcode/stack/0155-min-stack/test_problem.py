from random import Random

from problem import MinStack


def test_official_operation_sequence():
    stack = MinStack()
    assert stack.push(-2) is None
    assert stack.push(0) is None
    assert stack.push(-3) is None
    assert stack.getMin() == -3
    assert stack.pop() is None
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_duplicate_minima_and_reuse():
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
