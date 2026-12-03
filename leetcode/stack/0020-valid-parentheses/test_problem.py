from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('s', 'expected'), [
    ('()', True), ('()[]{}', True), ('(]', False), ('([])', True),
    ('([)]', False), ('(', False), (')', False), ('(((', False),
    ('}{', False), ('{[()]}[]', True), ('(()', False),
])
def test_examples_and_boundaries(s, expected):
    assert Solution().isValid(s) is expected


def test_small_strings_against_pair_reduction():
    # Independent oracle: repeatedly remove adjacent matched pairs.
    solver = Solution()
    for length in range(1, 6):
        for chars in product('()[]{}', repeat=length):
            text = ''.join(chars)
            reduced = text
            while True:
                after = reduced.replace('()', '').replace('[]', '').replace('{}', '')
                if after == reduced:
                    break
                reduced = after
            assert solver.isValid(text) is (reduced == ''), text


def test_maximum_length():
    solver = Solution()
    assert solver.isValid('(' * 5000 + ')' * 5000) is True
    assert solver.isValid('(' * 5000 + ')' * 4999 + ']') is False
    assert solver.isValid('()[]{}' * 1666 + '()[]') is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
