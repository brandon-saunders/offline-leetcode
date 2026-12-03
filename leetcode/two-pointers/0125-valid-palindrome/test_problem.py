from random import Random
import string

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "expected"), [
    ("A man, a plan, a canal: Panama", True),
    ("race a car", False),
    (" ", True),
    (".,:;!?", True),
    ("a", True),
    ("0P", False),
    ("1a2", False),
    ("1A-a1", True),
    ("ab_a", True),
    ("ab", False),
    (" a. ", True),
    ("12321", True),
    ("No 'x' in Nixon", True),
])
def test_examples_and_character_rules(s, expected):
    assert Solution().isPalindrome(s) is expected


@pytest.mark.parametrize("seed", range(100))
def test_printable_ascii_oracle(seed):
    rng = Random(seed)
    alphabet = ''.join(chr(i) for i in range(32, 127))
    s = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 150)))
    retained = ''.join(c.lower() for c in s if c in string.ascii_letters + string.digits)
    assert Solution().isPalindrome(s) is (retained == retained[::-1])
    core = ''.join(rng.choice(string.ascii_letters + string.digits) for _ in range(20))
    decorated = '! '.join(core + core[::-1].swapcase())
    assert Solution().isPalindrome(decorated) is True


def test_maximum_length():
    assert Solution().isPalindrome('!' * 200_000) is True
    assert Solution().isPalindrome('A' * 199_999 + 'b') is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
