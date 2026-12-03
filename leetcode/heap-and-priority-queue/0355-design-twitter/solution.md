# Solution: Design Twitter

## Baseline
- Maintain a global monotonically increasing `clock`, a list of `(timestamp, tweetId)` pairs per user, and a set of followees per user.
- On `postTweet`, increment `clock` and append `(clock, tweetId)` to the user's list so each user's tweets stay in chronological order.
- On `follow` and `unfollow`, add or discard `followeeId` in `following[followerId]` in O(1) time.
- On `getNewsFeed`, perform a k-way merge by pushing the latest tweet from `userId` and each followee into a max-heap keyed by negative timestamp.
- Pop the newest tweet up to 10 times, appending its `tweetId` to the feed and pushing the immediately older tweet from that same author if one exists.

## Complexity
**Time**: O(1) for `postTweet`, `follow`, `unfollow`; O(f) for `getNewsFeed`
- `postTweet`, `follow`, and `unfollow` perform O(1) amortized list append or hash set operations.
- For `f` relevant accounts (followees plus self), `heapify` builds the initial heap in O(f) time, and extracting at most 10 tweets takes O(10 log f) = O(log f) time, giving O(f) total.

```python
heapify(heap)                           # O(f) heap construction
while heap and len(feed) < 10:          # at most 10 iterations
    _, tweet, author, index = heappop(heap)  # O(log f)
    if index:
        heappush(heap, ...)                  # O(log f)
```

**Space**: O(T + E + U) total; O(f) auxiliary per `getNewsFeed`
- Persistent state stores `T` tweets, `E` follow edges, and `U` users across hash maps.
- `getNewsFeed` allocates a heap of at most `f` entries (one per followed account plus self).

```python
heap = []  # holds at most 1 active tweet per relevant account -> O(f) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import defaultdict

class Twitter:
    def __init__(self):
        self.clock = 0
        self.posts = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.clock += 1
        self.posts[userId].append((self.clock, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        # Gather all tweets from the user and everyone they follow, then sort by recency
        candidates = []
        for author in self.following[userId] | {userId}:
            candidates.extend(self.posts[author])
        candidates.sort(key=lambda item: item[0], reverse=True)
        return [tweet_id for _, tweet_id in candidates[:10]]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

# Time:  O(1) for post/follow/unfollow; O(M log M) for getNewsFeed where M is total tweets of followed users
# Space: O(T + E + U) persistent; O(M) temporary in getNewsFeed
```

</details>

<details>
<summary>Optimized: K-Way Merge with Max-Heap</summary>

```python
from collections import defaultdict
from heapq import heapify, heappush, heappop

class Twitter:
    def __init__(self):
        self.clock = 0
        self.posts = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.clock += 1
        self.posts[userId].append((self.clock, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        # Seed the max-heap (via negated timestamp) with the latest tweet from each relevant user
        heap = []
        for author in self.following[userId] | {userId}:
            tweets = self.posts[author]
            if tweets:
                index = len(tweets) - 1
                timestamp, tweet = tweets[index]
                heap.append((-timestamp, tweet, author, index))
        heapify(heap)

        # Pop up to 10 most recent tweets, advancing the pointer for each popped author
        feed = []
        while heap and len(feed) < 10:
            _, tweet, author, index = heappop(heap)
            feed.append(tweet)
            if index > 0:
                timestamp, previous = self.posts[author][index - 1]
                heappush(heap, (-timestamp, previous, author, index - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

# Time:  O(1) for post/follow/unfollow; O(f) for getNewsFeed (O(f) heapify + O(10 log f) pops)
# Space: O(T + E + U) persistent; O(f) temporary heap in getNewsFeed
```

</details>
