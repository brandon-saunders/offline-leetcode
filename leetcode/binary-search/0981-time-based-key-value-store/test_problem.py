from random import Random

from problem import TimeMap
from testinfo import run_ops


def test_official_operation_sequence():
    """Examples: the LeetCode example. set foo=bar at 1, get at 1 and 3 return bar, then set foo=bar2 at 4,
    get at 4 and 5 return bar2."""
    run_ops(
        TimeMap,
        ["TimeMap", "set", "get", "get", "set", "get", "get"],
        [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]],
        [None, None, "bar", "bar", None, "bar2", "bar2"],
    )


def test_missing_keys_boundaries_and_independent_instances():
    """Edge cases: a key that was never set, queries before the first timestamp, exactly at and between
    stored timestamps, a far-future query, two keys that do not mix, a fresh TimeMap with no shared
    state, and 100-character keys and values. getFromNewTimeMap calls get on a new TimeMap() while the
    first one is still alive."""

    class StoreAndFresh:
        def __init__(self):
            self.store = TimeMap()

        def set(self, key, value, timestamp):
            return self.store.set(key, value, timestamp)

        def get(self, key, timestamp):
            return self.store.get(key, timestamp)

        def getFromNewTimeMap(self, key, timestamp):
            return TimeMap().get(key, timestamp)

    key, value = "x" * 100, "9" * 100
    run_ops(
        StoreAndFresh,
        ["StoreAndFresh", "get", "set", "set", "set", "get", "get", "get", "get", "get", "get", "get", "get",
         "getFromNewTimeMap", "set", "get", "get"],
        [[], ["missing", 1], ["a", "z9", 2], ["b", "b1", 3], ["a", "a0", 10], ["a", 1], ["a", 2], ["a", 9],
         ["a", 10], ["a", 10000000], ["b", 2], ["b", 10], ["a", 3], ["a", 10], [key, value, 10000000],
         [key, 10000000], [key, 9999999]],
        [None, "", None, None, None, "", "z9", "z9", "a0", "a0", "", "b1", "z9", "", None, value, ""],
    )


def test_seeded_interleaved_histories():
    """Brute-force check: 900 sets on keys a-d with rising timestamps, each followed by 3 gets on a
    random key (or a missing one) at a random time, compared against a scan of all earlier writes."""
    rng = Random(981)
    writes = []
    ops, args, expected = ["TimeMap"], [[]], [None]
    timestamp = 1
    for step in range(900):
        timestamp += rng.randint(1, 5)
        key = rng.choice(['a', 'b', 'c', 'd'])
        value = f'v{rng.randrange(100)}'
        ops.append("set"), args.append([key, value, timestamp]), expected.append(None)
        writes.append((key, timestamp, value))
        for _ in range(3):
            query_key = rng.choice(['a', 'b', 'c', 'd', 'missing'])
            query_time = rng.randint(1, timestamp + 20)
            eligible = [(time, value) for key, time, value in writes if key == query_key and time <= query_time]
            ops.append("get"), args.append([query_key, query_time])
            expected.append(max(eligible)[1] if eligible else '')
    run_ops(TimeMap, ops, args, expected)


def test_many_writes_and_historical_reads():
    """Performance: 20,000 sets on one key at even timestamps, then gets at about 540 stored timestamps
    and at the odd time just after each one."""
    ops, args, expected = ["TimeMap"], [[]], [None]
    for time in range(1, 20001):
        ops.append("set"), args.append(["key", f"v{time}", time * 2]), expected.append(None)
    for time in range(20000, 0, -37):
        ops += ["get", "get"]
        args += [["key", time * 2], ["key", time * 2 + 1]]
        expected += [f"v{time}", f"v{time}"]
    run_ops(TimeMap, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
