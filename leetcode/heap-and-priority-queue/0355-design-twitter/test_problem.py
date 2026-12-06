from random import Random

from problem import Twitter

def test_example():
    """Examples: the LeetCode example. User 1 posts 5, follows 2, user 2 posts 6, so the feed is [6, 5];
    after unfollowing 2 it is [5] again.

    - A user's feed includes their own tweets, even with no follows.
    - Order the feed by posting time, newest first, using a global counter. Tweet ids are not timestamps.
    - unfollow must remove the followee's tweets from later feeds.
    """
    service = Twitter()
    assert service.postTweet(1,5) is None
    assert service.getNewsFeed(1) == [5]
    assert service.follow(1,2) is None
    assert service.postTweet(2,6) is None
    assert service.getNewsFeed(1) == [6,5]
    assert service.unfollow(1,2) is None
    assert service.getNewsFeed(1) == [5]

def test_feed_limit_history_and_nonmonotonic_ids():
    """Edge cases: an empty feed for an unknown user, unfollow without a follow, 30 tweets posted with
    falling ids, a repeated follow, and follow after unfollow. The feed holds at most 10 tweets.

    - User 2 posts ids 30 down to 1, then user 1 posts 0. The newest is 0, then 1, 2, ... Sorting by tweet id gives the wrong order.
    - Return only the 10 most recent tweets.
    - Following twice must not duplicate tweets. Store followees in a set, and unfollow of an unknown pair must not raise.
    """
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
    """Brute-force check: 1,000 seeded random post, follow, unfollow, and getNewsFeed calls over users 1-8,
    with tweet ids that decrease over time, compared against filtering a chronological log.

    - Ids go down as time goes up. Rank tweets by a timestamp you assign, never by id.
    - Merge the newest tweets of the user and each followee (a heap of k lists) and stop after 10.
    - Include the user's own tweets once. Adding the user to their own followee set and also merging their tweets separately shows each tweet twice.
    """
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
