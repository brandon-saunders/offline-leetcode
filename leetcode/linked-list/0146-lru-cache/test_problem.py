from random import Random

import pytest

from problem import LRUCache
from testinfo import run_ops


def test_example():
    """Examples: the LeetCode sequence with capacity 2. get(1) refreshes key 1, so put(3) evicts key 2
    and put(4) evicts key 1; expected [None, None, 1, None, -1, None, -1, 3, 4]."""
    run_ops(
        LRUCache,
        ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
        [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
        [None, None, None, 1, None, -1, None, -1, 3, 4],
    )


def test_update_refreshes_existing_entry_without_evicting():
    """Edge case: with capacity 2, put(1) and put(2), then put(1, 0) updates key 1 and makes it most
    recent, so put(3) evicts key 2. get(1) returns the new value 0."""
    run_ops(
        LRUCache,
        ["LRUCache", "put", "put", "put", "put", "get", "get", "get"],
        [[2], [1, 5], [2, 6], [1, 0], [3, 7], [2], [1], [3]],
        [None, None, None, None, None, -1, 0, 7],
    )


def test_capacity_one_and_reinsertion():
    """Edge case: capacity 1. Update key 0 to 100,000, insert key 10,000 (evicts 0), then insert key 0
    again (evicts 10,000)."""
    run_ops(
        LRUCache,
        ["LRUCache", "get", "put", "get", "put", "get", "put", "get", "put", "get", "get"],
        [[1], [0], [0, 0], [0], [0, 100_000], [0], [10_000, 99], [0], [0, 42], [10_000], [0]],
        [None, -1, None, 0, None, 100_000, None, -1, None, -1, 42],
    )


def test_cache_instances_are_independent():
    """Edge case: two caches with capacities 1 and 2 used side by side must not share entries."""

    class Pair:
        def __init__(self):
            self.first, self.second = LRUCache(1), LRUCache(2)

        def putFirst(self, key, value):
            return self.first.put(key, value)

        def putSecond(self, key, value):
            return self.second.put(key, value)

        def getFirst(self, key):
            return self.first.get(key)

        def getSecond(self, key):
            return self.second.get(key)

    run_ops(
        Pair,
        ["Pair", "putFirst", "getSecond", "putSecond", "putSecond", "getFirst", "getFirst", "getSecond",
         "getSecond"],
        [[], [1, 10], [1], [1, 20], [2, 30], [1], [2], [1], [2]],
        [None, None, -1, None, None, 10, -1, 20, 30],
    )


def test_maximum_capacity():
    """Performance: capacity 3,000 filled with keys 0-2999; get(0) refreshes key 0, so put(10000) evicts
    key 1. Then every remaining key is read back."""
    ops, args, expected = ["LRUCache"], [[3_000]], [None]
    for key in range(3_000):
        ops.append("put"), args.append([key, key * 10]), expected.append(None)
    ops += ["get", "put", "get", "get", "get"]
    args += [[0], [10_000, 100_000], [1], [0], [10_000]]
    expected += [0, None, -1, 0, 100_000]
    for key in range(2, 3_000):
        ops.append("get"), args.append([key]), expected.append(key * 10)
    run_ops(LRUCache, ops, args, expected)


def test_maximum_operation_count():
    """Performance: capacity 1 with 100,000 rounds of put(0, value) then get(0), 200,000 calls in total."""
    ops, args, expected = ["LRUCache"], [[1]], [None]
    for value in range(100_000):
        ops += ["put", "get"]
        args += [[0, value], [0]]
        expected += [None, value]
    run_ops(LRUCache, ops, args, expected)


@pytest.mark.parametrize("capacity", [1, 2, 5, 11])
@pytest.mark.parametrize("seed", range(12))
def test_generated_trace_against_timestamp_model(capacity, seed):
    """Brute-force check: 400 random get and put calls on keys 0-14 for capacities 1, 2, 5, and 11, compared
    against a model that evicts the key with the oldest last-use time. Then every key is read back."""
    rng = Random(seed)
    entries = {}
    ops, args, expected = ["LRUCache"], [[capacity]], [None]

    for time in range(400):
        key = rng.randrange(15)
        if rng.random() < 0.55:
            value = rng.randint(0, 100_000)
            ops.append("put"), args.append([key, value]), expected.append(None)
            entries[key] = (value, time)
            if len(entries) > capacity:
                oldest = min(entries, key=lambda entry: entries[entry][1])
                del entries[oldest]
        elif key in entries:
            value, _ = entries[key]
            ops.append("get"), args.append([key]), expected.append(value)
            entries[key] = (value, time)
        else:
            ops.append("get"), args.append([key]), expected.append(-1)

    for key in range(15):
        ops.append("get"), args.append([key]), expected.append(entries.get(key, (-1, None))[0])
    run_ops(LRUCache, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
