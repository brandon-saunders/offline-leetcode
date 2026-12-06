from functools import lru_cache
from itertools import product
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("tasks,n,expected", [
    param(list("AAABBB"),2,8, id="example-1"),
    param(list("ACABDB"),1,6, id="example-2"),
    param(list("AAABBB"),3,10, id="example-3"),
    param(["A"],100,1, id="single-task", marks=hint("One task never waits; there is no idle after the last task.")),
    param(list("AAAA"),0,4, id="no-cooldown", marks=hint("n = 0 means no gaps, so the answer is len(tasks).")),
    param(list("AAAA"),2,10, id="one-task-type", marks=hint("A _ _ A _ _ A _ _ A: (4 - 1) * 3 + 1 = 10.")),
    param(list("AABBCC"),1,6, id="no-idle-needed", marks=hint("The formula gives 5, but there are 6 tasks; return max(formula, len(tasks)).")),
    param(list("AAAABBBBCCCC"),3,15, id="three-tied-max", marks=hint("Three tasks share the max count 4: (4 - 1) * 4 + 3 = 15.")),
    param(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),100,26, id="all-distinct", marks=hint("Each task runs once, so no cooldown applies: 26.")),
])
def test_examples_and_edges(tasks, n, expected):
    """Examples and edge cases: the three LeetCode examples plus one task, n = 0, a single task type,
    tasks that fill every gap, ties for the max count, and 26 distinct tasks.

    - Formula: (max_count - 1) * (n + 1) + (number of tasks with max_count). Return the max of that and len(tasks).
    - Count every task tied for the max, not just one. Missing the ties undercounts three-tied-max.
    - No idle slots come after the last task; a simulation must stop when no tasks remain.
    """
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
    """Brute-force check: every mix of 0-3 copies each of A, B, C with cooldown 0-3, compared against a
    search over every schedule. The Message line shows the tasks and the cooldown.

    - Cooldown n means n other slots between two runs of the same task, so a cycle is n + 1 slots long.
    - When several tasks share the max count, the last cycle holds all of them.
    - Without the max(..., len(tasks)) the formula is too small when there are enough tasks to fill every idle slot.
    """
    for counts in product(range(4), repeat=3):
        if not any(counts):
            continue
        tasks = [label for label,c in zip("ABC",counts) for _ in range(c)]
        for cooldown in range(4):
            assert Solution().leastInterval(tasks[:],cooldown) == shortest_schedule(counts,cooldown), repr((tasks, cooldown))

def test_maximum_length_and_cooldown():
    """Performance: 10,000 copies of A with n = 100; the answer is 9,999 * 101 + 1 = 1,009,900.

    - Simulating slot by slot is about a million steps and slow. The counting formula is O(len(tasks)).
    - A heap simulation should jump over idle time per cycle of n + 1, not step one slot at a time.
    """
    assert Solution().leastInterval(["A"]*10000,100) == 1009900


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
