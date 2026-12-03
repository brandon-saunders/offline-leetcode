# Preface: 355. Design Twitter

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Medium · **Core Pattern:** Hash Maps + K-Way Merge with Max-Heap

---

## 1. Prerequisites & Core Concepts
### Hash Map + Hash Set (Adjacency & Chronological Logs)
- **What it is:** Two dictionaries keyed by `userId`: one maps each user to a list of their posted `(timestamp, tweetId)` pairs in chronological order, and the other maps each user to a `set` of users they follow.
- **How it works:** Appending to a user's list keeps every author's timeline naturally sorted by time without ever re-sorting. Using a `set` for followees makes repeated `follow` calls idempotent and `unfollow` safe and `O(1)`.
- **Key operations & costs:**
  - `posts[userId].append((clock, tweetId))`: `O(1)` amortized
  - `following[followerId].add(followeeId)` / `.discard(followeeId)`: `O(1)` average

### K-Way Merge with a Max-Heap
- **What it is:** Merging `f` already-sorted sequences (each followed author's timeline, read backward from newest to oldest) by keeping only the current "head" (newest unconsumed tweet) of each sequence in a max-heap.
- **How it works:** Instead of scanning all historical tweets across all `f` accounts, seed the heap with at most one tweet per relevant account, call `heapify` in `O(f)`, and extract at most `10` tweets. Each pop advances only that author's index by `-1`.
- **Key operations & costs:**
  - Build initial heap (`heapify` over `<= f` accounts): `O(f)`
  - Extract up to `10` tweets (`heappop` + optional `heappush`): `O(10 log f) = O(log f)`
  - Total `getNewsFeed` time: `O(f)` where `f` is the number of followed accounts plus self (`<= 500`)
- **Python toolkit:**
```python
from collections import defaultdict
from heapq import heapify, heappush, heappop
```
  - `defaultdict(list)` and `defaultdict(set)` avoid manual key-existence checks for new users.
  - `set.discard(x)` removes `x` if present and does nothing if absent — unlike `set.remove(x)`, which raises `KeyError`.
  - Negate the global monotonic `clock` (`-timestamp`) as the first tuple element so Python's min-heap acts as a max-heap ordered by recency.

---

## 2. Problem Reframing
- **In plain English:** Build an in-memory Twitter service supporting tweet posting, following/unfollowing other users, and fetching a user's news feed of up to the `10` most recent tweets authored by themselves or anyone they currently follow.
- **Input → Output:** `postTweet(userId, tweetId)`, `follow(followerId, followeeId)`, and `unfollow(followerId, followeeId)` mutate state and return `None`. `getNewsFeed(userId)` returns a list of `0` to `10` `tweetId`s sorted from newest to oldest.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "up to 10 tweet IDs, newest first" across self + followees | Top-`k` (`k = 10`) merge over multiple already-sorted per-user timelines → K-way merge with a max-heap. |
| "feed reflects current relationships, including earlier tweets from a followed account" | Do **not** precompute/fan-out feeds on write; pull dynamically from current followees on `getNewsFeed`. |
| `1 <= userId <= 500`, up to `3 * 10^4` calls, `0 <= tweetId <= 10^4` | `f <= 500` is small, while total tweets `M` across followed accounts can reach `3 * 10^4`; `O(f)` merge avoids sorting `M` tweets on every feed read. |
| "Following the same account repeatedly has the same effect as following it once" | Store followees in a `set`, not a `list`. |

**What this rules out:**
- **Fan-out on write (pushing tweets into every follower's feed list):** Breaks when a user later follows someone (must retroactively show older tweets) or unfollows someone (must purge their tweets).
- **Sorting by `tweetId`:** Tweet IDs are unique but **not** ordered by post time; you must maintain your own global monotonic `clock`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** In `getNewsFeed`, concatenate every tweet list from `userId` and all followees into one giant array and sort it by timestamp descending (`O(M log M)`). Or worse, compare `tweetId` directly assuming newer tweets have bigger IDs.
- **Counterexample / Bottleneck:**
  - **Wrong-order bug using `tweetId`:** User 1 posts `tweetId = 100`, then user 2 posts `tweetId = 5`. Sorting by `tweetId` returns `[100, 5]`, even though tweet `5` is strictly newer and the correct feed is `[5, 100]`.
  - **Gather-and-sort bottleneck:** If user 2 posts `15,000` tweets and user 1 (who follows user 2) calls `getNewsFeed` `15,000` times, gather-and-sort sorts `15,000` tweets per call (`~3 * 10^9` operations), whereas K-way merge only inspects the last `10` tweets from user 2 in `O(1)` per call!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Each user's `posts[u]` list is **already sorted chronologically** because tweets are appended with a strictly increasing global `clock`. Reading each list backward turns `getNewsFeed(userId)` into the classic **Merge `k` Sorted Lists** problem — except we stop after just `10` pops!
- **State / Invariant:**
  - `self.clock`: Global strictly increasing integer counter; every tweet gets a unique timestamp.
  - `self.posts[u]`: List of `(timestamp, tweetId)` pairs in ascending timestamp order.
  - `self.following[u]`: Set of currently followed `followeeId`s.
  - **Heap invariant during `getNewsFeed`:** The max-heap holds at most one active entry `(-timestamp, tweetId, author, index)` per relevant account — specifically the most recent *unemitted* tweet from that author.
- **Transition / Progression:** Popping the heap root always yields the globally newest remaining tweet across all relevant accounts. Pushing that same author's immediately older tweet at `index - 1` (if `index > 0`) restores the invariant for the next pick.

---

## 6. Visual Dry Run
Trace on **Example 1**:

```text
Call                 | State Update                                       | getNewsFeed Heap / Result
---------------------+----------------------------------------------------+-----------------------------------------
postTweet(1, 5)      | clock=1, posts[1]=[(1, 5)]                         | -
getNewsFeed(1)       | authors={1}                                        | heap=[(-1, 5, u=1, i=0)] -> pop 5 -> [5]
follow(1, 2)         | following[1]={2}                                   | -
postTweet(2, 6)      | clock=2, posts[2]=[(2, 6)]                         | -
getNewsFeed(1)       | authors={1, 2}                                     | heap=[(-2, 6, u=2, i=0), (-1, 5, u=1, i=0)]
                     |                                                    | pop 6 (i=0, done), pop 5 (i=0, done) -> [6, 5]
unfollow(1, 2)       | following[1]={}                                    | -
getNewsFeed(1)       | authors={1}                                        | heap=[(-1, 5, u=1, i=0)] -> pop 5 -> [5]
```

**How `index - 1` advances when an author has multiple tweets:** Suppose `posts[1] = [(1, 5), (3, 7)]` and `posts[2] = [(2, 6), (4, 8)]`.
- Initial heap (latest per author): `[(-4, 8, u=2, i=1), (-3, 7, u=1, i=1)]`
- Pop `(-4, 8, u=2, i=1)` → emit `8`, push `posts[2][0]` → `(-2, 6, u=2, i=0)`
- Pop `(-3, 7, u=1, i=1)` → emit `7`, push `posts[1][0]` → `(-1, 5, u=1, i=0)`
- Next pops emit `6`, then `5`, producing `[8, 7, 6, 5]` without ever scanning older tweets beyond the top 10.

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):** Set `self.clock = 0`, `self.posts = defaultdict(list)`, and `self.following = defaultdict(set)`.
2. **Simple mutations (`postTweet`, `follow`, `unfollow`):**
   - `postTweet`: Increment `self.clock` and append `(self.clock, tweetId)` to `self.posts[userId]`.
   - `follow`: Add `followeeId` to `self.following[followerId]`.
   - `unfollow`: Discard `followeeId` from `self.following[followerId]`.
3. **Seed heap (`getNewsFeed`):**
   - Collect the set of relevant authors: `self.following[userId] | {userId}`.
   - For each author with a non-empty `posts[author]`, grab the last index `len(tweets) - 1` and append `(-timestamp, tweetId, author, index)` to a list `heap`, then call `heapify(heap)`.
4. **Extract & Finalize (`getNewsFeed`):**
   - Loop while `heap` is non-empty and `len(feed) < 10`: pop the newest tuple, append `tweetId` to `feed`, and if `index > 0`, push `(-prev_ts, prev_tweet, author, index - 1)`.
   - Return `feed`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `getNewsFeed` for a brand-new user with no posts and no followees → returns `[]`.
  - `unfollow` on a user who was never followed → safe with `set.discard`, crashes with `set.remove`.
  - Fewer than `10` total tweets available → loop terminates naturally when `heap` becomes empty.
- **Implementation traps:**
  - **Forgetting to include `userId`'s own tweets:** Always iterate over `self.following[userId] | {userId}` (without mutating `self.following[userId]`, so a user never accidentally unfollows themselves!).
  - **Duplicate authors if `userId` were in `following[userId]`:** Using set union `|` guarantees each author is seeded at most once (and avoids duplicate tweets in the feed).
  - **Tuple tie-breaking:** Because `self.clock` increments strictly on every `postTweet`, every `-timestamp` is globally unique, so Python never needs to compare later tuple elements during heap comparisons.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `23. Merge k Sorted Lists` | `run 23` | The exact K-way heap merge engine used inside `getNewsFeed`, except merging linked lists completely rather than stopping at 10 items. |
| `632. Smallest Range Covering Elements from K Lists` | Not in repo | Same multi-list pointer-advancement pattern with a heap, tracking the running maximum alongside the heap minimum. |
| `146. LRU Cache` | `run 146` | Another classic stateful system-design problem combining hash maps with an auxiliary structure for `O(1)` updates. |
| `380. Insert Delete GetRandom O(1)` | Not in repo | Combines hash maps and dynamic arrays to meet strict per-operation complexity targets. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we need a global `clock` counter instead of ordering tweets by `tweetId`?
2. Why does `getNewsFeed` run in `O(f)` time (where `f` is followees + 1) regardless of how many thousands of historical tweets those users have posted?
3. What bug occurs if you implement `getNewsFeed` by adding `userId` directly into `self.following[userId]` instead of taking the temporary union `self.following[userId] | {userId}`?

</details>
