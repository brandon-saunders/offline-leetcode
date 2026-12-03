from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('s', 'expected'), [
    ('()', True), ('(*)', True), ('(*))', True), ('(', False),
    (')', False), ('*', True), (')(', False), ('*(', False),
    ('*)', True), ('((*)', True), ('())*', False),
    ('*' * 100, True), ('(' * 50 + '*' * 50, True),
    ('*' * 50 + '(' * 50, False), ('(' * 51 + '*' * 49, False),
])
def test_examples_and_boundaries(s, expected):
    assert Solution().checkValidString(s) is expected


def test_all_small_strings_against_explicit_states():
    for n in range(1, 8):
        for chars in product('()*', repeat=n):
            balances = {0}
            for char in chars:
                changes = (1,) if char == '(' else (-1,) if char == ')' else (-1,0,1)
                balances = {b + delta for b in balances for delta in changes if b + delta >= 0}
            s = ''.join(chars)
            assert Solution().checkValidString(s) is (0 in balances), s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
