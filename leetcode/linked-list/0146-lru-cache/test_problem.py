from random import Random

import pytest

from problem import LRUCache


def run_operations(cache, operations):
    return [getattr(cache, operation)(*args) for operation, *args in operations]


def test_example():
    """Examples: the LeetCode sequence with capacity 2. get(1) refreshes key 1, so put(3) evicts key 2
    and put(4) evicts key 1; expected [None, None, 1, None, -1, None, -1, 3, 4].

    - A successful get must move the key to most recently used. Otherwise put(3, 3) evicts key 1 instead of key 2.
    - Evict only when a new key would push the size past capacity, and evict from the least recently used end.
    - put must return None and get must return -1 for missing keys.
    """
    operations = [
        ("put", 1, 1), ("put", 2, 2), ("get", 1), ("put", 3, 3), ("get", 2),
        ("put", 4, 4), ("get", 1), ("get", 3), ("get", 4),
    ]
    assert run_operations(LRUCache(2), operations) == [
        None, None, 1, None, -1, None, -1, 3, 4,
    ]


def test_update_refreshes_existing_entry_without_evicting():
    """Edge case: with capacity 2, put(1) and put(2), then put(1, 0) updates key 1 and makes it most
    recent, so put(3) evicts key 2. get(1) returns the new value 0.

    - put on an existing key must update the value and move it to most recently used, without evicting anything.
    - Do not count an update as a new entry. Checking len before the key lookup evicts a key too early.
    - The new value 0 is falsy. Check `key in cache`, not `if cache.get(key)`.
    """
    cache = LRUCache(2)
    assert cache.put(1, 5) is None
    assert cache.put(2, 6) is None
    assert cache.put(1, 0) is None
    assert cache.put(3, 7) is None
    assert cache.get(2) == -1
    assert cache.get(1) == 0
    assert cache.get(3) == 7


def test_capacity_one_and_reinsertion():
    """Edge case: capacity 1. Update key 0 to 100,000, insert key 10,000 (evicts 0), then insert key 0
    again (evicts 10,000).

    - With capacity 1, every new key evicts the only stored key. Updating the same key must not evict it.
    - An evicted key must be removed from both the dict and the linked list, or a later put sees stale state.
    - get on a missing key returns -1 and changes nothing.
    """
    cache = LRUCache(1)
    assert cache.get(0) == -1
    cache.put(0, 0)
    assert cache.get(0) == 0
    cache.put(0, 100_000)
    assert cache.get(0) == 100_000
    cache.put(10_000, 99)
    assert cache.get(0) == -1
    cache.put(0, 42)
    assert cache.get(10_000) == -1
    assert cache.get(0) == 42


def test_cache_instances_are_independent():
    """Edge case: two caches with capacities 1 and 2 used side by side must not share entries.

    - Create the dict and the list sentinels in __init__ on self. Class-level attributes are shared by every instance.
    - A mutable default argument (like a dict default in __init__) is also shared between instances.
    """
    first = LRUCache(1)
    second = LRUCache(2)
    first.put(1, 10)
    assert second.get(1) == -1
    second.put(1, 20)
    second.put(2, 30)
    assert first.get(1) == 10
    assert first.get(2) == -1
    assert second.get(1) == 20
    assert second.get(2) == 30


def test_maximum_capacity():
    """Performance: capacity 3,000 filled with keys 0-2999; get(0) refreshes key 0, so put(10000) evicts
    key 1. Then every remaining key is read back.

    - After get(0), the oldest key is 1, not 0. A get must move its key to the most recent end.
    - Finding the least recently used key by scanning all entries is O(capacity) per call. Use a dict plus a doubly linked list (or OrderedDict) for O(1).
    """
    cache = LRUCache(3_000)
    for key in range(3_000):
        cache.put(key, key * 10)

    assert cache.get(0) == 0
    cache.put(10_000, 100_000)
    assert cache.get(1) == -1
    assert cache.get(0) == 0
    assert cache.get(10_000) == 100_000
    for key in range(2, 3_000):
        assert cache.get(key) == key * 10


def test_maximum_operation_count():
    """Performance: capacity 1 with 100,000 rounds of put(0, value) then get(0), 200,000 calls in total.

    - Any O(n) step per call, like list.remove or list.index on a recency list, adds up over 200,000 calls.
    - Updating key 0 must replace its value, not add a second node for the same key.
    """
    cache = LRUCache(1)
    for value in range(100_000):
        assert cache.put(0, value) is None
        assert cache.get(0) == value


@pytest.mark.parametrize("capacity", [1, 2, 5, 11])
@pytest.mark.parametrize("seed", range(12))
def test_generated_trace_against_timestamp_model(capacity, seed):
    """Brute-force check: 400 random get and put calls on keys 0-14 for capacities 1, 2, 5, and 11, compared
    against a model that evicts the key with the oldest last-use time. Then every key is read back.

    - On a successful get or any put, move the key to the most recent end: unlink the node, then add it back at that end.
    - A failed get must not change recency or add the key.
    - When evicting, delete the evicted key from the dict too. A stale dict entry returns a value that should be -1.
    """
    rng = Random(seed)
    cache = LRUCache(capacity)
    entries = {}

    for time in range(400):
        key = rng.randrange(15)
        if rng.random() < 0.55:
            value = rng.randint(0, 100_000)
            assert cache.put(key, value) is None, f"step {time}: put({key}, {value})"
            entries[key] = (value, time)
            if len(entries) > capacity:
                oldest = min(entries, key=lambda entry: entries[entry][1])
                del entries[oldest]
        elif key in entries:
            value, _ = entries[key]
            assert cache.get(key) == value, f"step {time}: get({key})"
            entries[key] = (value, time)
        else:
            assert cache.get(key) == -1, f"step {time}: get({key})"

    for key in range(15):
        assert cache.get(key) == entries.get(key, (-1, None))[0], f"after 400 steps: get({key})"


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
