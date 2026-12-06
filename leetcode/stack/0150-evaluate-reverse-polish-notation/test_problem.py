from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('tokens', 'expected'), [
    param(['2','1','+','3','*'], 9, id="example-1"),
    param(['4','13','5','/','+'], 6, id="example-2"),
    param(['10','6','9','3','+','-11','*','/','*','17','+','5','+'], 22, id="example-3"),
    param(['-200'], -200, id="single-negative-number", marks=hint("A lone '-200' is a number, not the '-' operator; return it as is.")),
    param(['7','-3','/'], -2, id="divide-by-negative", marks=hint("7 / -3 is -2.33; truncate toward zero to -2. Python's 7 // -3 gives -3.")),
    param(['-7','3','/'], -2, id="negative-dividend", marks=hint("-7 / 3 truncates to -2, not -3.")),
    param(['-7','-3','/'], 2, id="both-negative", marks=hint("-7 / -3 is 2.33, which truncates to 2.")),
    param(['3','7','-'], -4, id="subtract-order", marks=hint("The first pop is the right operand: 3 - 7 = -4, not 7 - 3.")),
    param(['0','3','/'], 0, id="zero-dividend", marks=hint("0 / 3 is 0.")),
    param(['1','2','3','*','-'], -5, id="nested-right-operand", marks=hint("2 * 3 is evaluated first, then 1 - 6 = -5.")),
])
def test_examples_and_operand_order(tokens, expected):
    """Examples and edge cases: the three LeetCode examples plus a single negative number, division with
    each sign combination, operand order for '-', and a nested right operand.

    - Pop the right operand first, then the left, and compute left op right. Swapping them breaks '-' and '/'.
    - Division truncates toward zero. Use int(left / right), not left // right, which floors negative results.
    - A token like '-11' is a number. Check for the four operator strings exactly instead of testing the first character.
    """
    assert Solution().evalRPN(tokens[:]) == expected


def test_generated_expression_trees():
    """Brute-force check: 400 random expression trees of depth up to 3 with operands -9..9, converted to
    RPN and compared against evaluating the tree directly. The Message line shows the tokens.

    - Negative results of '/' must truncate toward zero; check int(left / right) against left // right.
    - Negative operands appear as tokens like '-4'; they must be pushed as numbers.
    - Keep every value an int. left / right without int() gives a float like 3.5 that changes later results.
    """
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
        assert solver.evalRPN(tokens) == expected, tokens


def test_large_expression():
    """Performance: 5000 '1' tokens followed by 4999 '+' tokens; the answer is 5000.

    - The stack grows to 5000 entries before any operator. A recursive evaluator from the end may hit deep recursion; a loop with a list is O(n).
    - Rebuilding the token list after each operator (slicing or list.pop(0)) is O(n^2).
    """
    tokens = ['1'] * 5000 + ['+'] * 4999
    assert Solution().evalRPN(tokens) == 5000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
