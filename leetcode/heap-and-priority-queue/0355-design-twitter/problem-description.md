# 355. Design Twitter

Medium

Implement a small social feed service with the class `Twitter`:

- `Twitter()` creates the service.
- `postTweet(userId, tweetId)` records a newly posted tweet; tweet IDs are globally unique.
- `getNewsFeed(userId)` returns up to 10 tweet IDs, newest first. Include tweets by the user and by users they currently follow.
- `follow(followerId, followeeId)` adds a following relationship.
- `unfollow(followerId, followeeId)` removes that relationship if present.

The three mutating methods return `None`. Following the same account repeatedly has the same effect as following it once. The feed reflects current relationships, including earlier tweets from a followed account. Users cannot follow themselves.

### Example 1

**Input:** `operations = ["Twitter","postTweet","getNewsFeed","follow","postTweet","getNewsFeed","unfollow","getNewsFeed"], arguments = [[],[1,5],[1],[1,2],[2,6],[1],[1,2],[1]]`

**Output:** `[null,null,[5],null,null,[6,5],null,[5]]`

**Explanation:** Tweet 6 was posted after tweet 5. Following user 2 includes it; unfollowing user 2 removes it from user 1's feed.

## Constraints

- `1 <= userId, followerId, followeeId <= 500`
- `0 <= tweetId <= 10^4`; all posted tweet IDs are unique.
- At most `3 * 10^4` total method calls, excluding construction.
- A user cannot follow themselves.

Source: [LeetCode](https://leetcode.com/problems/design-twitter/) · [public statement mirror](https://leetcode.doocs.org/en/lc/355/).
