from functools import lru_cache
from itertools import product
import pytest

from problem import Solution

@pytest.mark.parametrize("tasks,n,expected", [
    (list("AAABBB"),2,8), (list("ACABDB"),1,6), (list("AAABBB"),3,10),
    (["A"],100,1), (list("AAAA"),0,4), (list("AAAA"),2,10),
    (list("AABBCC"),1,6), (list("AAAABBBBCCCC"),3,15),
    (list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),100,26),
])
def test_examples_and_edges(tasks, n, expected):
    assert Solution().leastInterval(tasks[:], n) == expected

def shortest_schedule(counts, cooldown):
    @lru_cache(None)
    def solve(left, waits):
        if not any(left):
            return 0
        available = [i for i,c in enumerate(left) if c and waits[i] == 0]
        if not available:
            return 1 + solve(left, tuple(max(0,w-1) for w in waits))
        results = []
        for i in available:
            remaining = list(left)
            remaining[i] -= 1
            after = [max(0,w-1) for w in waits]
            after[i] = cooldown
            results.append(1 + solve(tuple(remaining), tuple(after)))
        return min(results)
    return solve(tuple(counts), (0,)*len(counts))

def test_small_schedules_against_state_search():
    for counts in product(range(4), repeat=3):
        if not any(counts):
            continue
        tasks = [label for label,c in zip("ABC",counts) for _ in range(c)]
        for cooldown in range(4):
            assert Solution().leastInterval(tasks[:],cooldown) == shortest_schedule(counts,cooldown)

def test_maximum_length_and_cooldown():
    assert Solution().leastInterval(["A"]*10000,100) == 1009900


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
