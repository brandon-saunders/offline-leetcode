from random import Random

from problem import TimeMap


def test_official_operation_sequence():
    store = TimeMap()
    assert store.set('foo', 'bar', 1) is None
    assert store.get('foo', 1) == 'bar'
    assert store.get('foo', 3) == 'bar'
    assert store.set('foo', 'bar2', 4) is None
    assert store.get('foo', 4) == 'bar2'
    assert store.get('foo', 5) == 'bar2'


def test_missing_keys_boundaries_and_independent_instances():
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
            assert store.get(query_key, query_time) == expected


def test_many_writes_and_historical_reads():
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
