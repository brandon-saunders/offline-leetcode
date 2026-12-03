# Preface: 138. Copy List with Random Pointer

> **Topic:** `linked-list` · **Difficulty:** Medium · **Core Pattern:** Two-Pass Identity Hash Map Deep Copy

---

## 1. Prerequisites & Core Concepts
### Hash Map Keyed by Object Identity (Graph/Pointer Cloning)
- **What it is:** A dictionary `copies` mapping each original `Node` instance directly to its newly allocated `Node` clone (`original_node -> copied_node`).
- **How it works:** A linked list with arbitrary `random` pointers is really a **directed graph** (every node has out-degree at most 2: `next` and `random`), which may contain forward jumps, backward jumps, shared targets, and self-loops. Cloning a general pointer graph in two passes separates **node creation** from **edge wiring**: once every original node has a registered clone in `copies`, resolving any `next` or `random` target is a single O(1) dictionary lookup.
- **Key operations & costs:**
  - Allocate and register `copies[node] = Node(node.val)`: **O(1)** expected time per node.
  - Resolve `copies.get(node.next)` and `copies.get(node.random)`: **O(1)** expected time per pointer.
  - Total: **O(n)** expected time, **O(n)** auxiliary space (excluding the O(n) output nodes). *(A bonus O(1)-space interweaving technique also exists by temporarily splicing each clone right after its original.)*
- **Python toolkit:** No standard-library imports are needed—this problem relies on Python's built-in `dict` and object hashing:
  - By default, user-defined Python classes (like `Node`) are **hashable by object identity** (`id(node)`), so two distinct nodes with the same `.val` (e.g. `Node(3)` and `Node(3)`) are distinct dictionary keys and never collide.
  - `copies.get(ptr)` cleanly returns `None` when `ptr` is `None` (no `if ptr is not None:` guard or pre-populating `{None: None}` required).

---

## 2. Problem Reframing
- **In plain English:** Produce an exact, completely independent deep copy of a singly linked list where every node carries an extra `random` pointer that can point to any node in the list (including itself) or `None`. Every pointer in the copied list must target copied nodes only, never original nodes.
- **Input → Output:** Given `head: Node | None`, return the head of the cloned list (`None` if `head` is `None`), leaving the original list untouched.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "deep copy ... No link in the copied list may reference an original node" | Every `next` and `random` pointer must be remapped from original object addresses to cloned object addresses. |
| "`random` may reference any node in this list, including itself, or be `None`" | Forward references and cycles exist—you cannot wire `random` until the target node's clone exists (or is lazily created via a map). |
| Example 3: `[[3,null],[3,0],[3,null]]` ("Equal values still represent three distinct nodes") | **Never** key the map by `node.val`; key by the `Node` reference itself! |
| `0 <= n <= 1000` | O(n) two-pass hash map easily runs in microseconds; avoids O(n²) linear searches for random targets. |

**What this rules out:**
- **Value-keyed lookup (`copies[node.val]`):** Collides immediately whenever duplicate values exist (Example 3).
- **Linear search for random targets:** Scanning an array of original nodes to find the index of `current.random` takes O(n) per node → O(n²) overall.
- **Simple single-pass cloning without a map:** Fails whenever `random` points forward to a node not yet allocated or backward to a node whose clone isn't tracked.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) try to clone `next` and `random` in one pass by creating `Node(curr.random.val)` whenever `curr.random` is present, or (b) build a hash map keyed by `curr.val`.
- **Counterexample / Bottleneck:**
  - *(a) On-the-fly cloning:* On Example 2 `[[1, 1], [2, 1]]`, cloning node `0`'s `random` creates a brand-new `Node(2)` separate from the `Node(2)` created when walking `next`—now the list has **three** nodes instead of two, and node `1`'s self-loop `random` points to the wrong object (or recurses infinitely).
  - *(b) Keying by `.val`:* On Example 3 `[[3, null], [3, 0], [3, null]]`, all three nodes share `val = 3`, so `copies[3]` gets overwritten twice and ends up mapping to index 2 instead of index 0!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Decouple **creating the vertices** from **connecting the edges**. Because `next` forms a simple acyclic chain reaching every node in the list, a single `next` traversal is guaranteed to discover all `n` nodes. Pass 1 allocates one clone per original node and records the bijection `copies[orig] = clone`. Once that bijection is complete, Pass 2 simply translates every pointer (`next` and `random`) through the lookup table `copies.get(...)`.
- **State / Invariant:**
  - After Pass 1: `copies` contains an exact 1-to-1 entry for every node reachable from `head`, where each `copies[orig]` is a fresh `Node(orig.val)` with `next=None, random=None`.
  - During Pass 2: For every node already visited, `copies[node].next` and `copies[node].random` point exclusively to clones in `copies` (or `None`), mirroring `node.next` and `node.random`.
- **Transition / Progression:**
  - **Pass 1:** Walk `current` from `head` to `None`, populating `copies[current] = Node(current.val)`.
  - **Pass 2:** Walk `current` from `head` to `None` again; set `copies[current].next = copies.get(current.next)` and `copies[current].random = copies.get(current.random)`.
  - Return `copies.get(head)`. *(Bonus O(1)-space variant: instead of a dictionary, temporarily interweave each clone right after its original `A -> A' -> B -> B'` so `orig.next` acts as the map, assign `orig.next.random = orig.random.next`, then unweave both lists.)*

---

## 6. Visual Dry Run
Input: `head = [[7, null], [13, 0], [11, 4], [10, 2], [1, 0]]`
Let originals be `N0(7) -> N1(13) -> N2(11) -> N3(10) -> N4(1)` and clones be `C0..C4`.

```text
Pass 1: Allocate all clones along next chain
  copies = {
    N0: C0(7),
    N1: C1(13),
    N2: C2(11),
    N3: C3(10),
    N4: C4(1),
  }
  (No links wired yet; original list is completely untouched.)

Pass 2: Wire each clone's next and random via copies.get(...)
  curr | orig.next | orig.random | clone.next           | clone.random
  -----+-----------+-------------+----------------------+---------------------
   N0  | N1        | None        | copies.get(N1) = C1  | copies.get(None) = None
   N1  | N2        | N0          | copies.get(N2) = C2  | copies.get(N0)   = C0
   N2  | N3        | N4  <--fwd! | copies.get(N3) = C3  | copies.get(N4)   = C4
   N3  | N4        | N2          | copies.get(N4) = C4  | copies.get(N2)   = C2
   N4  | None      | N0          | copies.get(None)=None| copies.get(N0)   = C0

Result: return copies.get(N0) -> C0
  C0(7, rand=None) -> C1(13, rand=C0) -> C2(11, rand=C4) -> C3(10, rand=C2) -> C4(1, rand=C0)
```

*(Highlight at `N2`: its `random` points forward to `N4`, which already exists in `copies` thanks to Pass 1—zero special handling needed!)*

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty dictionary `copies = {}` and set `current = head`.
2. **Pass 1 (Allocate clones):** While `current is not None`, store `copies[current] = Node(current.val)` and advance `current = current.next`.
3. **Pass 2 (Wire pointers):** Reset `current = head`. While `current is not None`:
   - Fetch `copied = copies[current]`.
   - Set `copied.next = copies.get(current.next)`.
   - Set `copied.random = copies.get(current.random)`.
   - Advance `current = current.next`.
4. **Finalize:** Return `copies.get(head)` (which automatically returns `None` when `head` is `None`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty list (`head = None`): both loops skip cleanly; `copies.get(None)` returns `None`.
  - Self-referencing `random` (`node.random is node`, as in Example 2): Pass 1 already registered `copies[node]`, so `copies.get(node)` correctly wires `copied.random = copied`.
  - Duplicate values (Example 3: `[3, 3, 3]`): distinct `Node` instances hash by identity, so all three map to separate clones.
  - All `random` pointers `None`: `copies.get(None)` returns `None` without `KeyError`.
- **Implementation traps:**
  - **Using `copies[current.next]` instead of `copies.get(current.next)`:** Raises `KeyError: None` on the tail node (and on any `None` random pointer) unless `{None: None}` was pre-inserted.
  - **Accidentally assigning `copied.random = current.random`:** Shallow-copies a pointer to an *original* node, violating the deep-copy requirement.
  - **Mutating the original list (in the O(1)-space interweaving bonus):** If you try the interweaving optimization and forget to restore every `original.next` link in Pass 3, the judge rejects the solution for corrupting the input list.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `133. Clone Graph` | `run 133` | Same `original -> clone` identity-map deep-copy pattern, generalized from a 2-pointer list to arbitrary cyclic graphs via DFS/BFS. |
| `430. Flatten a Multilevel Doubly Linked List` | Not in repo | Another linked list augmented with an extra structural pointer (`child`), requiring careful pointer rewiring without losing references. |
| `146. LRU Cache` | `run 146` | Also pairs a hash map with linked-list node references for O(1) lookup of exact node objects. |
| `141. Linked List Cycle` | `run 141` | Deals with cyclic node pointers—a good reminder of why naive traversal without tracking visited/cloned nodes loops infinitely on `random` cycles. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does keying `copies` by `Node` object identity work in Python, and what concrete input breaks if you key by `node.val` instead?
2. Why does separating node allocation (Pass 1) from pointer wiring (Pass 2) effortlessly handle forward `random` links and self-loops?
3. How does the O(1)-space interweaving bonus eliminate the hash map while still locating `original.random`'s clone in O(1) time?

</details>
