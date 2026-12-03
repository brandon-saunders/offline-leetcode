from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('s', 'expected'), [
    ('ababcbacadefegdehijhklij', [9,7,8]), ('eccbbbbdec', [10]),
    ('ababcc', [4,2]), ('a', [1]), ('abc', [1,1,1]), ('abac', [3,1]),
    ('abca', [4]), ('aabbcc', [2,2,2]), ('a' * 500, [500]),
    ('abcdefghijklmnopqrstuvwxyz', [1] * 26),
])
def test_examples_and_boundaries(s, expected):
    assert Solution().partitionLabels(s) == expected


def test_against_all_legal_cut_positions():
    for n in range(1, 8):
        for chars in product('abc', repeat=n):
            s = ''.join(chars)
            # A boundary is legal exactly when its two sides share no letter.
            cuts = [0] + [i for i in range(1, n) if set(s[:i]).isdisjoint(s[i:])] + [n]
            expected = [b - a for a, b in zip(cuts, cuts[1:])]
            assert Solution().partitionLabels(s) == expected, s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
