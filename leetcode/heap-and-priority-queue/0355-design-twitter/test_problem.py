from random import Random

from problem import Twitter
from testinfo import run_ops


def test_example():
    """Examples: the LeetCode example. User 1 posts 5, follows 2, user 2 posts 6, so the feed is [6, 5];
    after unfollowing 2 it is [5] again."""
    run_ops(
        Twitter,
        ["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"],
        [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]],
        [None, None, [5], None, None, [6, 5], None, [5]],
    )

def test_feed_limit_history_and_nonmonotonic_ids():
    """Edge cases: an empty feed for an unknown user, unfollow without a follow, 30 tweets posted with
    falling ids, a repeated follow, and follow after unfollow. The feed holds at most 10 tweets."""
    ten = [0,1,2,3,4,5,6,7,8,9]
    ops = ["Twitter", "getNewsFeed", "unfollow"] + ["postTweet"] * 31
    args = [[], [500], [1, 2]] + [[2, tweet] for tweet in range(30, 0, -1)] + [[1, 0]]
    expected = [None, [], None] + [None] * 31
    ops += ["follow", "follow", "getNewsFeed", "getNewsFeed", "unfollow", "getNewsFeed", "follow", "getNewsFeed"]
    args += [[1, 2], [1, 2], [1], [1], [1, 2], [1], [1, 2], [1]]
    expected += [None, None, ten, ten, None, [0], None, ten]
    run_ops(Twitter, ops, args, expected)
    run_ops(Twitter, ["Twitter", "getNewsFeed"], [[], [1]], [None, []])

def test_seeded_operations_against_chronological_log():
    """Brute-force check: 1,000 seeded random post, follow, unfollow, and getNewsFeed calls over users 1-8,
    with tweet ids that decrease over time, compared against filtering a chronological log."""
    rng = Random(355)
    ops, args, expected = ["Twitter"], [[]], [None]
    log = []
    follows = {u: set() for u in range(1,9)}
    next_tweet = 10000
    for _ in range(1000):
        user = rng.randrange(1,9)
        other = rng.choice([u for u in range(1,9) if u != user])
        operation = rng.randrange(4)
        if operation == 0:
            ops.append("postTweet"), args.append([user, next_tweet]), expected.append(None)
            log.append((user, next_tweet))
            next_tweet -= 1
        elif operation == 1:
            ops.append("follow"), args.append([user, other]), expected.append(None)
            follows[user].add(other)
        elif operation == 2:
            ops.append("unfollow"), args.append([user, other]), expected.append(None)
            follows[user].discard(other)
        else:
            feed = [tweet for author, tweet in reversed(log) if author == user or author in follows[user]][:10]
            ops.append("getNewsFeed"), args.append([user]), expected.append(feed)
    run_ops(Twitter, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
