# Run the tests from the repo root:
#   run 355
#   run 0355-design-twitter
#   run 355 -v               # verbose output
#   run 355 -k <test_name>   # run only matching tests
#   run 355 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 355
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Twitter:

    def __init__(self):
        raise NotImplementedError()

    def postTweet(self, userId: int, tweetId: int) -> None:
        raise NotImplementedError()

    def getNewsFeed(self, userId: int) -> list[int]:
        raise NotImplementedError()

    def follow(self, followerId: int, followeeId: int) -> None:
        raise NotImplementedError()

    def unfollow(self, followerId: int, followeeId: int) -> None:
        raise NotImplementedError()


if __name__ == "__main__":
    # twitter = Twitter()
    # twitter.postTweet(1, 5)
    # print(twitter.getNewsFeed(1))
    # # expected: [5]
    # twitter.follow(1, 2)
    # twitter.postTweet(2, 6)
    # print(twitter.getNewsFeed(1))
    # # expected: [6, 5]
    # twitter.unfollow(1, 2)
    # print(twitter.getNewsFeed(1))
    # # expected: [5]
    pass
