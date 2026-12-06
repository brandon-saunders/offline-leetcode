from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('tokens', 'expected'), [
    param(['2','1','+','3','*'], 9, id="example-1"),
    param(['4','13','5','/','+'], 6, id="example-2"),
    param(['10','6','9','3','+','-11','*','/','*','17','+','5','+'], 22, id="example-3"),
    param(['-200'], -200, id="single-negative-number"),
    param(['7','-3','/'], -2, id="divide-by-negative"),
    param(['-7','3','/'], -2, id="negative-dividend"),
    param(['-7','-3','/'], 2, id="both-negative"),
    param(['3','7','-'], -4, id="subtract-order"),
    param(['0','3','/'], 0, id="zero-dividend"),
    param(['1','2','3','*','-'], -5, id="nested-right-operand"),
])
def test_examples_and_operand_order(tokens, expected):
    """Examples and edge cases: the three LeetCode examples plus a single negative number, division with
    each sign combination, operand order for '-', and a nested right operand."""
    check(lambda: Solution().evalRPN(tokens[:]), expected, inputs={"tokens": tokens})


def test_generated_expression_trees():
    """Brute-force check: 400 random expression trees of depth up to 3 with operands -9..9, converted to
    RPN and compared against evaluating the tree directly."""
    rng = Random(150)
    solver = Solution()

    def generate(depth):
        if depth == 0 or rng.randrange(4) == 0:
            value = rng.randint(-9, 9)
            return [str(value)], value
        left_tokens, left = generate(depth - 1)
        right_tokens, right = generate(depth - 1)
        operator = rng.choice(['+', '-', '*', '/'] if right else ['+', '-', '*'])
        if operator == '+':
            value = left + right
        elif operator == '-':
            value = left - right
        elif operator == '*':
            value = left * right
        else:
            # Values here are small enough for exact-enough float truncation.
            value = int(left / right)
        return left_tokens + right_tokens + [operator], value

    for _ in range(400):
        tokens, expected = generate(3)
        check(lambda: solver.evalRPN(tokens), expected, inputs={"tokens": tokens})


def test_large_expression():
    """Performance: 5000 '1' tokens followed by 4999 '+' tokens; the answer is 5000."""
    tokens = ['1'] * 5000 + ['+'] * 4999
    check(lambda: Solution().evalRPN(tokens), 5000, inputs={"tokens": tokens})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
