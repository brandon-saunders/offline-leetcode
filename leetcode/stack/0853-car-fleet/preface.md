# Preface: 853. Car Fleet

> **Topic:** `stack` · **Difficulty:** Medium · **Core Pattern:** Sort + Monotonic Stack / Greedy Leader Scan

---

## 1. Prerequisites & Core Concepts

### Sorting Coupled Attributes + Monotonic Stack (Collapsing to a Running Maximum)
- **What it is:** A two-phase technique: first reorder entities along a physical dimension (`position`) so dependencies flow strictly one way, then scan them while maintaining a monotonic stack of "blocking leaders" (strictly increasing arrival times).
- **How it works:** Because cars cannot pass one another, a car can only be blocked by cars starting **ahead** of it (closer to `target`). Once sorted from closest to `target` down to farthest, each car's fate depends solely on the arrival time of the fleet immediately in front of it. Every time a trailing car's unobstructed arrival time is `<=` the fleet ahead, it catches up and merges; only a strictly larger arrival time starts a new fleet. Since we never pop existing fleets—we only append strictly larger arrival times and inspect the top—the monotonic stack also collapses to a single running-maximum variable (greedy scan).
- **Key operations & costs:**
  - Pair & sort `(position, speed)` descending by `position`: `O(n log n)` time, `O(n)` space.
  - Monotonic stack check (`arrival_time > top`) & push: `O(1)` per car, `O(n)` total across all cars.
  - Greedy running-maximum scan (space-optimized stack): `O(1)` per car, `O(1)` extra state beyond the sorted pairs.
- **Python toolkit:** No standard-library imports are required; this problem relies purely on Python built-ins:
  - `zip(position, speed)` pairs each car's position with its speed lazily.
  - `sorted(zip(position, speed), reverse=True)` sorts tuples lexicographically—descending by `position` first—in `O(n log n)` time using Timsort. (Since all positions are distinct, `speed` never breaks ties.)
  - A Python `list` serves as the monotonic stack (`fleet_times.append(...)`, `fleet_times[-1]`, `len(fleet_times)`), or two integers `(last_distance, last_speed)` track the top fleet's arrival fraction exactly without floating-point division.
  - Python's arbitrary-precision `int` makes exact cross-multiplication (`distance * last_speed > last_distance * velocity`) overflow-free and immune to floating-point rounding bugs.

---

## 2. Problem Reframing
- **In plain English:** Multiple cars start at unique mile markers on a single-lane road heading toward `target`, each with a constant speed. Faster cars cannot overtake slower ones; when a car catches a slower car or group ahead of it, it slows down to match them and forms one combined fleet. Count how many separate fleets reach `target`.
- **Input → Output:** Given an integer `target` and two equal-length integer arrays `position` and `speed` (`n >= 1`), return an integer representing the total number of fleets that arrive at `target` (cars meeting *exactly* at `target` merge into one fleet).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "A car cannot pass one ahead of it" + "travel together at the fleet's slower speed" | One-way blocking dependency ordered by starting `position`: a car's outcome is completely determined by cars ahead of it, never behind it. |
| `1 <= n <= 10^5`, `0 < target <= 10^6`, `0 < speed[i] <= 10^6` | `O(n log n)` (sort + linear scan) fits easily; `O(n^2)` pairwise simulation or `O(n * target)` time-stepping (`10^11` ops) will TLE. |
| "Cars that first meet exactly at the target count as one fleet" | Merge condition is non-strict (`arrival_time <= fleet_ahead_time`); a new fleet forms only on a **strict** inequality (`>`). |
| Positions are distinct (`0 <= position[i] < target`) | Sorting descending by `position` gives a unique, unambiguous front-to-back ordering along the road. |

**What this rules out:**
- **Discrete time-step simulation:** Not only is `target <= 10^6` too large to step through for `10^5` cars, collisions also happen at arbitrary rational times (e.g., `t = 4/3`), so integer time ticks misorder merges.
- **Interval merging on `(position, speed)` directly:** Merging isn't based on static spatial overlap—it is governed by **arrival time** `(target - position) / speed` evaluated in front-to-back position order.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Process cars left-to-right (from farthest to closest) and check if each car is faster than the car immediately ahead of it—or simulate collisions pairwise in chronological order.
- **Counterexample / Bottleneck:** Comparing a car only against the *initial* speed of the car immediately ahead fails because that front car may get slowed down by an even slower bottleneck further up the road.
  - Take `target = 16`, `position = [0, 4, 8]`, `speed = [3, 4, 1]`.
  - Looking left-to-right at Car A (`pos=0, speed=3`) vs. Car B (`pos=4, speed=4`): since `speed[A] = 3 < speed[B] = 4`, A appears unable to ever catch B.
  - In reality, Car B catches Car C (`pos=8, speed=1`) at `t = (8 - 4) / (4 - 1) = 4/3` (mile `9.33`) and drops to speed `1`, arriving at `t = (16 - 8) / 1 = 8.0`.
  - Meanwhile, Car A's unobstructed arrival time is `(16 - 0) / 3 ≈ 5.33 <= 8.0`, so Car A catches the slowed `{B, C}` fleet at `t = 4.0` (mile `12`)—producing **1** fleet, not **2**.
  - Processing **front-to-back** (descending `position`) eliminates this domino-effect surprise because every fleet ahead has already settled on its true arrival time.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A car `i` behind a fleet `F` catches `F` at or before `target` **if and only if** car `i`'s unobstructed arrival time `t_i = (target - position[i]) / speed[i]` is less than or equal to `F`'s arrival time `t_F`. Why? Because `i` starts strictly behind `F`; if `i` would reach `target` at or before `t_F` on an empty road, its continuous trajectory must cross `F`'s trajectory at some point `<= target`. Once it hits `F`, it inherits `F`'s speed and arrival time `t_F`—so `F`'s arrival time never changes!
- **State / Invariant:** After processing the `k` cars closest to `target`, the monotonic stack `fleet_times` holds the strictly increasing arrival times of all fleets formed so far, ordered from front (closest to `target`) to back (rear-most blocking fleet at `fleet_times[-1]`). In the greedy scan, `(last_distance, last_speed)` stores that exact same rear-most fleet's arrival time as the fraction `last_distance / last_speed`, and `fleets` holds the stack's length.
- **Transition / Progression:** Moving front-to-back guarantees that when we inspect car `i`, the rear-most fleet immediately blocking the lane ahead of `i` has already finalized its arrival time `t_last`.
  - If `t_i <= t_last`: car `i` catches that fleet at or before `target` and merges into it (no new fleet; `t_last` unchanged).
  - If `t_i > t_last`: car `i` cannot catch the fleet ahead before `target`, so it becomes the leader of a new slower fleet (`t_last` updates to `t_i`, fleet count increments by 1).

---

## 6. Visual Dry Run
Trace on **Example 1**: `target = 12`, `position = [10, 8, 0, 5, 3]`, `speed = [2, 4, 1, 1, 3]`.

First, pair and sort descending by `position`: `[(10, 2), (8, 4), (5, 1), (3, 3), (0, 1)]`.

```text
Step | Car (pos, spd) | Dist = 12-pos | Time = d/v | Compare vs top (last_d/last_v) | Decision      | Stack (fleet_times)
-----+----------------+---------------+------------+--------------------------------+---------------+---------------------
init | —              | —             | —          | top = 0/1 (0.0)                | —             | []
  1  | (10, 2)        | 2             | 1.0 (2/2)  | 2*1 > 0*2  (2 > 0, True)       | New fleet #1  | [1.0]
  2  | (8, 4)         | 4             | 1.0 (4/4)  | 4*2 > 2*4  (8 > 8, False)      | Merge into #1 | [1.0]
  3  | (5, 1)         | 7             | 7.0 (7/1)  | 7*2 > 2*1  (14 > 2, True)      | New fleet #2  | [1.0, 7.0]
  4  | (3, 3)         | 9             | 3.0 (9/3)  | 9*1 > 7*3  (9 > 21, False)     | Merge into #2 | [1.0, 7.0]
  5  | (0, 1)         | 12            | 12.0(12/1) | 12*1 > 7*1 (12 > 7, True)      | New fleet #3  | [1.0, 7.0, 12.0]
```

**Key decisions highlighted:**
- **Step 2:** Car `(8, 4)` ties `(10, 2)` at `t = 1.0`—they meet *right at* mile `12`, so `>` is `False` and they merge into Fleet #1.
- **Step 4:** Car `(3, 3)` would finish in `3.0` hours unobstructed, faster than Fleet #2's `7.0` hours, so it catches `(5, 1)` at mile `6` (`t = 1.0`) and is trapped behind it.
- **Result:** `len(fleet_times) == 3` (fleets: `{(10,2), (8,4)}`, `{(5,1), (3,3)}`, `{(0,1)}`).

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Combine `position` and `speed` into `(position, speed)` pairs and sort in **descending** order of `position`.
   - Either initialize an empty stack `fleet_times` (stack version), or initialize `fleets = 0` and a sentinel fraction `last_distance = 0, last_speed = 1` representing arrival time `0` (greedy scan version).
2. **Main loop:**
   - Iterate through each `(place, velocity)` in the descending sorted order (closest to `target` first).
   - Compute `distance = target - place`.
3. **Update / Transition:**
   - Check whether the current car arrives **strictly later** than the rear-most fleet ahead:
     - *Stack version:* compute `arrival_time = distance / velocity`; if the stack is empty or `arrival_time > fleet_times[-1]`, push `arrival_time`.
     - *Exact-integer greedy version:* check `distance * last_speed > last_distance * velocity`; if true, increment `fleets` and update `(last_distance, last_speed) = (distance, velocity)`.
   - Otherwise, do nothing—the car merges into the existing fleet ahead and does not alter that fleet's arrival time.
4. **Finalize:**
   - Return `len(fleet_times)` (stack version) or `fleets` (greedy scan version).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single car (`n = 1`): always produces `1` fleet; ensure the sentinel (`last_distance = 0, last_speed = 1`) works since `target - position[i] >= 1 > 0` and `speed[i] > 0`, making `distance * 1 > 0 * velocity` strictly true on the first car.
  - All cars arrive at the exact same instant (or merge into the front-most car, as in Example 3): every car after the first has `arrival_time <= first_time`, returning `1`.
  - Cars starting at `position = 0` with `target = 10^6` and `speed = 1` vs. another car with `distance = 999999, speed = 1`: distances and speeds reach `10^6`, so cross-products reach `10^{12}` (exact in Python's arbitrary-precision integers).
- **Implementation traps:**
  - **Using `>=` instead of `>`:** Cars that tie in arrival time meet *at* `target` and must count as **one** fleet; using `>=` wrongly splits them into two fleets.
  - **Floating-point precision vs. exact comparison:** While standard IEEE-754 64-bit floats have 53 bits of significand (~`9 * 10^{15}` precision) and distinguish fractions with denominators `<= 10^6` here, cross-multiplying `distance * last_speed > last_distance * velocity` avoids division and floating-point edge cases completely.
  - **Integer floor division (`//`):** Never use `(target - place) // velocity`; truncating fractional arrival times falsely treats `1.9` and `1.1` as equal (`1 == 1`) and corrupts merge decisions.
  - **Wrong sort direction:** Sorting ascending by `position` processes rear cars before knowing what bottlenecks lie ahead, breaking the invariant.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `739. Daily Temperatures` | `run 739` | Core monotonic stack pattern finding the next strictly greater boundary; Car Fleet scans sorted arrival times with a monotonic increasing stack where only the stack's top/size matters. |
| `901. Online Stock Span` | Not in repo | Also collapses dominated entries behind a blocking leader on a monotonic stack, but runs online in arrival order and aggregates popped counts rather than sorting first. |
| `56. Merge Intervals` | `run 56` | Uses the exact same "sort first, then single-pass greedy merge against the running leader" structure (`start <= last_end` mirrors `arrival_time <= last_fleet_time`). |
| `1288. Remove Covered Intervals` | Not in repo | Sorts along one coordinate and tracks a single running maximum to test whether each element is absorbed by an earlier leader or survives on its own. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must cars be sorted in **descending** order of `position` (closest to `target` first) instead of ascending order?
2. When a faster trailing car catches a slower fleet ahead of it, why doesn't the fleet's arrival time change—and why does `arrival_time <= last_fleet_time` (non-strict) mean they merge?
3. How do you compare two cars' arrival times `(target - p1) / s1` and `(target - p2) / s2` without floating-point division, and why does that comparison stay valid given the problem constraints?

</details>
