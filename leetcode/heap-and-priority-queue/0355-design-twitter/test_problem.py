from random import Random

from problem import Twitter

def test_example():
    service = Twitter()
    assert service.postTweet(1,5) is None
    assert service.getNewsFeed(1) == [5]
    assert service.follow(1,2) is None
    assert service.postTweet(2,6) is None
    assert service.getNewsFeed(1) == [6,5]
    assert service.unfollow(1,2) is None
    assert service.getNewsFeed(1) == [5]

def test_feed_limit_history_and_nonmonotonic_ids():
    service = Twitter()
    assert service.getNewsFeed(500) == []
    assert service.unfollow(1,2) is None
    for tweet in range(30, 0, -1):
        service.postTweet(2, tweet)
    service.postTweet(1, 0)
    assert service.follow(1,2) is None
    assert service.follow(1,2) is None
    assert service.getNewsFeed(1) == [0,1,2,3,4,5,6,7,8,9]
    assert service.getNewsFeed(1) == [0,1,2,3,4,5,6,7,8,9]
    service.unfollow(1,2)
    assert service.getNewsFeed(1) == [0]
    service.follow(1,2)
    assert service.getNewsFeed(1) == [0,1,2,3,4,5,6,7,8,9]
    assert Twitter().getNewsFeed(1) == []

def test_seeded_operations_against_chronological_log():
    rng = Random(355)
    service = Twitter()
    log = []
    follows = {u: set() for u in range(1,9)}
    next_tweet = 10000
    for _ in range(1000):
        user = rng.randrange(1,9)
        other = rng.choice([u for u in range(1,9) if u != user])
        operation = rng.randrange(4)
        if operation == 0:
            service.postTweet(user, next_tweet)
            log.append((user, next_tweet))
            next_tweet -= 1
        elif operation == 1:
            service.follow(user, other)
            follows[user].add(other)
        elif operation == 2:
            service.unfollow(user, other)
            follows[user].discard(other)
        else:
            expected = [tweet for author, tweet in reversed(log) if author == user or author in follows[user]][:10]
            assert service.getNewsFeed(user) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
