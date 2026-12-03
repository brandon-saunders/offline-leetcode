# Preface: 146. LRU Cache

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Hash Map + Doubly Linked List

---

## 1. Prerequisites & Core Concepts
### Doubly Linked List with Circular Sentinel
- **What it is:** A linked sequence of nodes where every node holds both `prev` and `next` references, closed into a ring through a single dummy sentinel node (`_root`) so that `_root.next` is always the oldest (LRU) entry and `_root.prev` is always the newest (MRU) entry.
- **How it works:** Unlike a singly linked list, having a `prev` pointer lets you unlink *any* node in `O(1)` given only a reference to that node—no search for its predecessor is needed. Using a circular sentinel (initialized with `root.prev = root.next = root`) eliminates every `None` check on empty, single-element, head, and tail updates.
- **Key operations & costs:**
  - Detach an arbitrary node given its reference: `O(1)`
  - Append a node at the MRU end (`_root.prev`): `O(1)`
  - Evict the LRU node at the front (`_root.next`): `O(1)`

### Hash Map Indexing into List Nodes (and Python's `OrderedDict`)
- **What it is:** A hash map (`dict[int, _Node]`) that maps each cached `key` directly to its `_Node` object inside the doubly linked list.
- **How it works:** The hash map supplies `O(1)` average-time key lookup, while the doubly linked list supplies `O(1)` recency reordering and eviction. Neither structure alone can do both in `O(1)`. Note that each `_Node` must store its `key` *as well as* its `value`, so that when you evict `_root.next` from the list you know which `key` to delete from the hash map.
- **Key operations & costs:**
  - Lookup / insert / delete by `key` in `dict`: `O(1)` average
  - Combined `get(key)` and `put(key, value)`: `O(1)` average time, `O(capacity)` space
- **Python toolkit:**
```python
from collections import OrderedDict
```
  - `OrderedDict` is Python's built-in hash map + doubly linked list: `move_to_end(key)` refreshes an entry to MRU in `O(1)`, and `popitem(last=False)` evicts the LRU entry from the front in `O(1)`.
  - For interviews (and to master the underlying mechanics), implement the custom `_Node` + `dict` + circular sentinel directly; both approaches appear in `solution.md` and share the exact same `O(1)` complexity.

---

## 2. Problem Reframing
- **In plain English:** Design a fixed-capacity key-value store that tracks recency of use. Every `get` hit, `put` update, or `put` insert promotes that key to "most recently used"; whenever a new insertion exceeds `capacity`, drop the "least recently used" key—all in `O(1)` average time per call.
- **Input → Output:**
  - `LRUCache(capacity)`: initialize empty cache with max size `capacity >= 1`.
  - `get(key)` → stored integer `value` (and mark as MRU), or `-1` on miss (no state change).
  - `put(key, value)` → `None`; overwrite & mark MRU if `key` exists, else insert as MRU and evict the LRU entry if size exceeds `capacity`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Both `get` and `put` must run in `O(1)` average time" | Forbids `O(c)` linear scans/shifts (`list.remove`, `pop(0)`) and `O(log c)` heaps/balanced trees. |
| Up to `200,000` calls and `capacity <= 3,000` | An `O(c)`-per-op solution does up to `6 * 10^8` operations and risks TLE; `O(1)` per op handles `2 * 10^5` calls effortlessly. |
| Needs both key lookup AND arbitrary promotion to the newest end + eviction from the oldest end | Classic composite data structure signal: pair a **hash map** (random key access) with a **doubly linked list** (constant-time splice & end eviction). |

**What this rules out:**
- **Hash map + dynamic array / `deque`:** Finding an arbitrary key to move it to the back takes `O(capacity)` time.
- **Hash map + min-heap (timestamp priority queue):** Promoting an accessed key or lazily cleaning stale timestamps takes `O(log capacity)` time, violating the strict `O(1)` requirement.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Keep a `dict` for `key -> value` and a Python `list` recording usage order (`order.remove(key); order.append(key)` on use, `order.pop(0)` on eviction). Or, when building a doubly linked list, store only `value` inside each node.
- **Counterexample / Bottleneck:**
  - With a `list`, `remove(key)` scans up to `capacity` elements and `pop(0)` shifts the entire array—`O(capacity)` per operation, blowing up on `200,000` calls with `capacity = 3,000`.
  - If your `_Node` stores only `value` (forgetting `key`), then on eviction (`capacity = 2`, `put(1, 10)`, `put(2, 20)`, `put(3, 30)`), you find the oldest node (`value = 10`) at `_root.next`, detach it from the list, and then have **no `O(1)` way** to look up its key `1` to remove it from `_nodes`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Split responsibilities across two synchronized structures that point to each other: the `dict` maps `key -> node` for instant lookup, and the doubly linked list orders those exact same `node` objects by recency so any node can be plucked out and re-inserted at the MRU end in four pointer writes.
- **State / Invariant:**
  - Every entry currently in the cache exists in **both** `_nodes` (keyed by `node.key`) and the circular doubly linked list—never in just one.
  - Circular sentinel `_root` invariant:
    - `_root.next` is the **least recently used (LRU)** node (or `_root` itself when empty).
    - `_root.prev` is the **most recently used (MRU)** node (or `_root` itself when empty).
    - Walking `.next` from `_root.next` to `_root.prev` visits nodes strictly from oldest to newest.
  - Size invariant: `len(_nodes) <= capacity` after every operation completes.
- **Transition / Progression:**
  - Two atomic list helpers power everything: `_detach(node)` bridges `node.prev` and `node.next` together; `_append_recent(node)` inserts `node` directly between `_root.prev` and `_root`.
  - `_refresh(node)` is simply `_detach(node)` followed by `_append_recent(node)`.
  - `get` calls `_refresh` on a hit; `put` updates + calls `_refresh` on an existing key, or creates + appends + optionally evicts `_root.next` on a new key.

---

## 6. Visual Dry Run
Tracing Example 1 with `capacity = 2` (showing list order from LRU `_root.next` to MRU `_root.prev`):

```text
Op         | Ret | List (LRU -> MRU)       | Map Keys | Key Decision
-----------+-----+-------------------------+----------+-------------------------------------
init(2)    |  —  | []                      | {}       | _root.prev = _root.next = _root
put(1, 1)  |  —  | [1:1]                   | {1}      | Append (1,1) before _root
put(2, 2)  |  —  | [1:1, 2:2]              | {1, 2}   | Append (2,2) as MRU
get(1)     |  1  | [2:2, 1:1]              | {1, 2}   | Hit! _detach(1), _append_recent(1)
put(3, 3)  |  —  | [1:1, 3:3]              | {1, 3}   | Append (3,3) -> size 3 > 2:
           |     |                         |          | evict _root.next (2:2) & del map[2]
get(2)     | -1  | [1:1, 3:3]              | {1, 3}   | Miss -> return -1 (order unchanged)
put(4, 4)  |  —  | [3:3, 4:4]              | {3, 4}   | Append (4,4) -> size 3 > 2:
           |     |                         |          | evict _root.next (1:1) & del map[1]
get(1)     | -1  | [3:3, 4:4]              | {3, 4}   | Miss -> return -1
get(3)     |  3  | [4:4, 3:3]              | {3, 4}   | Hit! Refresh key 3 to MRU
get(4)     |  4  | [3:3, 4:4]              | {3, 4}   | Hit! Refresh key 4 to MRU
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Define `_Node(key, value)` with `prev` and `next` defaulting to `self`.
   - Store `_capacity`, an empty dict `_nodes: dict[int, _Node]`, and a circular sentinel `_root = _Node()`.
2. **Helper methods (list plumbing):**
   - `_detach(node)`: link `node.prev.next = node.next` and `node.next.prev = node.prev`.
   - `_append_recent(node)`: splice `node` between `previous = _root.prev` and `_root` (4 pointer assignments).
   - `_refresh(node)`: call `_detach(node)`, then `_append_recent(node)`.
3. **`get(key)`:**
   - Look up `node = _nodes.get(key)`. If `None`, return `-1`.
   - Call `_refresh(node)` and return `node.value`.
4. **`put(key, value)`:**
   - Look up `node = _nodes.get(key)`. If it exists, update `node.value = value`, call `_refresh(node)`, and return (do **not** evict!).
   - Otherwise, allocate `_Node(key, value)`, store `_nodes[key] = node`, and call `_append_recent(node)`.
   - If `len(_nodes) > _capacity`, grab `oldest = _root.next`, call `_detach(oldest)`, and delete `_nodes[oldest.key]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `capacity = 1`: every distinct `put` immediately evicts the sole previous node; the circular sentinel handles detaching the only real node cleanly without null-pointer edge cases.
  - Updating an existing key when the cache is already full (`len == capacity`): must overwrite the value and refresh recency *without* evicting anything.
  - Key or value equal to `0` (`0 <= key <= 10,000`, `0 <= value <= 100,000`): never test `if node.value:` as a truthiness check—always check `if node is None:`.
- **Implementation traps:**
  - **Forgetting to delete the evicted key from `_nodes`:** Causes `get(evicted_key)` to resurrect a detached ghost node and corrupts `len(_nodes)`.
  - **Pointer update order in `_append_recent`:** Save `previous = self._root.prev` before overwriting `self._root.prev = node`, otherwise `self._root.prev.next` points to `node` itself and breaks the list.
  - **Checking `len(_nodes) == _capacity` before checking whether `key` already exists in `put`:** Would wrongly evict another entry when you are merely updating an existing key.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `460. LFU Cache` | Not in repo | Escalates LRU by evicting the *least frequently* used key (breaking ties by LRU), maintaining one doubly linked list per frequency bucket plus a `min_freq` tracker. |
| `380. Insert Delete GetRandom O(1)` | Not in repo | Another classic composite `O(1)` design pairing a hash map with a second structure—using a swap-with-last array instead of a doubly linked list. |
| `895. Maximum Frequency Stack` | Not in repo | Pairs hash maps with frequency-indexed stacks for `O(1)` frequency-and-recency retrieval, sharing the bucketed design mindset with cache problems. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must each doubly linked list node store its `key` in addition to its `value`?
2. How does a single circular sentinel `_root` eliminate all `None` checks when detaching or appending nodes?
3. What bug occurs in `put(key, value)` if you check capacity and evict *before* checking whether `key` is already in the cache?

</details>
