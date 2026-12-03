# 787. Cheapest Flights Within K Stops

Medium

Cities are numbered `0` through `n - 1`. Each `[u, v, price]` in `flights` is a directed flight from `u` to `v` with the given price.

Return the cheapest total price from `src` to `dst` using at most `k` intermediate stops. Thus a route may use at most `k + 1` flights. Return `-1` if no route meets the stop limit.

## Example 1

**Input:** `n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1`

**Output:** `700`

**Explanation:** Route 0 → 1 → 3 costs 700. Route 0 → 1 → 2 → 3 costs less but has two stops.

| Directed flight | Price |
| --- | ---: |
| 0 → 1 | 100 |
| 1 → 2 | 100 |
| 2 → 0 | 100 |
| 1 → 3 | 600 |
| 2 → 3 | 200 |

## Example 2

**Input:** `n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1`

**Output:** `200`

**Explanation:** Route 0 → 1 → 2 has one stop.

| Directed flight | Price |
| --- | ---: |
| 0 → 1 | 100 |
| 1 → 2 | 100 |
| 0 → 2 | 500 |

## Example 3

**Input:** `n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0`

**Output:** `500`

**Explanation:** With no intermediate stop, only the direct flight qualifies. The flight graph is the same as in example 2.

## Constraints

- `2 <= n <= 100`.
- `0 <= len(flights) <= n * (n - 1) / 2`.
- Every flight has three integers; endpoints lie in `[0, n - 1]` and differ.
- `1 <= price <= 10⁴`.
- There are no multiple flights between two cities.
- `0 <= src, dst, k < n`; `src != dst`.

Source: [LeetCode](https://leetcode.com/problems/cheapest-flights-within-k-stops/) · [public statement mirror](https://leetcode.doocs.org/en/lc/787/).
