from random import Random

from problem import TimeMap


def test_official_operation_sequence():
    """Examples: the LeetCode example. set foo=bar at 1, get at 1 and 3 return bar, then set foo=bar2 at 4,
    get at 4 and 5 return bar2.

    - get must return the value with the largest timestamp <= the query, not only an exact timestamp match. get('foo', 3) has no entry at 3.
    - set returns None; do not return the stored value or the list.
    - Keep every (timestamp, value) pair per key; overwriting the old value breaks history reads.
    """
    store = TimeMap()
    assert store.set('foo', 'bar', 1) is None
    assert store.get('foo', 1) == 'bar'
    assert store.get('foo', 3) == 'bar'
    assert store.set('foo', 'bar2', 4) is None
    assert store.get('foo', 4) == 'bar2'
    assert store.get('foo', 5) == 'bar2'


def test_missing_keys_boundaries_and_independent_instances():
    """Edge cases: a key that was never set, queries before the first timestamp, exactly at and between
    stored timestamps, a far-future query, two keys that do not mix, a fresh TimeMap with no shared
    state, and 100-character keys and values.

    - Return "" when the key is missing or every stored timestamp is greater than the query. Use dict.get or a check, not store[key].
    - With bisect_right on timestamps, the answer is index - 1; index 0 means "" (do not wrap to the last entry with [-1]).
    - Keep the data on self in __init__, not as a class attribute, or a new TimeMap() sees old keys.
    """
    store = TimeMap()
    assert store.get('missing', 1) == ''
    assert store.set('a', 'z9', 2) is None
    assert store.set('b', 'b1', 3) is None
    assert store.set('a', 'a0', 10) is None
    assert store.get('a', 1) == ''
    assert store.get('a', 2) == 'z9'
    assert store.get('a', 9) == 'z9'
    assert store.get('a', 10) == 'a0'
    assert store.get('a', 10000000) == 'a0'
    assert store.get('b', 2) == ''
    assert store.get('b', 10) == 'b1'
    assert store.get('a', 3) == 'z9'
    assert TimeMap().get('a', 10) == ''
    key, value = 'x' * 100, '9' * 100
    assert store.set(key, value, 10000000) is None
    assert store.get(key, 10000000) == value
    assert store.get(key, 9999999) == ''


def test_seeded_interleaved_histories():
    """Brute-force check: 900 sets on keys a-d with rising timestamps, each followed by 3 gets on a
    random key (or a missing one) at a random time, compared against a scan of all earlier writes.
    The Message line shows the key and query time.

    - Each key needs its own sorted list; a single shared list returns another key's value.
    - Query times can fall between writes or after the last write. Check both bisect boundaries.
    - Query times past the newest timestamp must return the newest value, not "".
    """
    rng = Random(981)
    store = TimeMap()
    writes = []
    timestamp = 1
    for step in range(900):
        timestamp += rng.randint(1, 5)
        key = rng.choice(['a', 'b', 'c', 'd'])
        value = f'v{rng.randrange(100)}'
        assert store.set(key, value, timestamp) is None
        writes.append((key, timestamp, value))
        for _ in range(3):
            query_key = rng.choice(['a', 'b', 'c', 'd', 'missing'])
            query_time = rng.randint(1, timestamp + 20)
            eligible = [(time, value) for key, time, value in writes if key == query_key and time <= query_time]
            expected = max(eligible)[1] if eligible else ''
            assert store.get(query_key, query_time) == expected, repr((query_key, query_time))


def test_many_writes_and_historical_reads():
    """Performance: 20,000 sets on one key at even timestamps, then gets at about 540 stored timestamps
    and at the odd time just after each one.

    - Binary search each key's timestamp list for O(log m) gets. A linear scan per get is O(m) and slow when one key holds every write.
    - Odd query times fall between two writes and must return the earlier value. Exact-match lookups return "" there.
    - set timestamps strictly increase, so appending keeps each list sorted; no sorting is needed.
    """
    store = TimeMap()
    for time in range(1, 20001):
        assert store.set('key', f'v{time}', time * 2) is None
    for time in range(20000, 0, -37):
        assert store.get('key', time * 2) == f'v{time}'
        assert store.get('key', time * 2 + 1) == f'v{time}'


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
