from random import Random

import pytest

from problem import LRUCache


def run_operations(cache, operations):
    return [getattr(cache, operation)(*args) for operation, *args in operations]


def test_example():
    operations = [
        ("put", 1, 1), ("put", 2, 2), ("get", 1), ("put", 3, 3), ("get", 2),
        ("put", 4, 4), ("get", 1), ("get", 3), ("get", 4),
    ]
    assert run_operations(LRUCache(2), operations) == [
        None, None, 1, None, -1, None, -1, 3, 4,
    ]


def test_update_refreshes_existing_entry_without_evicting():
    cache = LRUCache(2)
    assert cache.put(1, 5) is None
    assert cache.put(2, 6) is None
    assert cache.put(1, 0) is None
    assert cache.put(3, 7) is None
    assert cache.get(2) == -1
    assert cache.get(1) == 0
    assert cache.get(3) == 7


def test_capacity_one_and_reinsertion():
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
    cache = LRUCache(1)
    for value in range(100_000):
        assert cache.put(0, value) is None
        assert cache.get(0) == value


@pytest.mark.parametrize("capacity", [1, 2, 5, 11])
@pytest.mark.parametrize("seed", range(12))
def test_generated_trace_against_timestamp_model(capacity, seed):
    rng = Random(seed)
    cache = LRUCache(capacity)
    entries = {}

    for time in range(400):
        key = rng.randrange(15)
        if rng.random() < 0.55:
            value = rng.randint(0, 100_000)
            assert cache.put(key, value) is None
            entries[key] = (value, time)
            if len(entries) > capacity:
                oldest = min(entries, key=lambda entry: entries[entry][1])
                del entries[oldest]
        elif key in entries:
            value, _ = entries[key]
            assert cache.get(key) == value
            entries[key] = (value, time)
        else:
            assert cache.get(key) == -1

    for key in range(15):
        assert cache.get(key) == entries.get(key, (-1, None))[0]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
