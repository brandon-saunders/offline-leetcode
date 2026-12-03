from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('tokens', 'expected'), [
    (['2','1','+','3','*'], 9), (['4','13','5','/','+'], 6),
    (['10','6','9','3','+','-11','*','/','*','17','+','5','+'], 22),
    (['-200'], -200), (['7','-3','/'], -2), (['-7','3','/'], -2),
    (['-7','-3','/'], 2), (['3','7','-'], -4),
    (['0','3','/'], 0), (['1','2','3','*','-'], -5),
])
def test_examples_and_operand_order(tokens, expected):
    assert Solution().evalRPN(tokens[:]) == expected


def test_generated_expression_trees():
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
    tokens = ['1'] * 5000 + ['+'] * 4999
    assert Solution().evalRPN(tokens) == 5000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
