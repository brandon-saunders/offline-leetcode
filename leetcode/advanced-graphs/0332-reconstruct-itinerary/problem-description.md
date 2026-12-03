# 332. Reconstruct Itinerary

Hard

Each entry `[departure, arrival]` in `tickets` is one directed flight ticket. Return an itinerary beginning at `"JFK"` that uses every ticket exactly once. Repeated identical entries are separate tickets.

At least one valid itinerary exists. Among valid itineraries, return the lexicographically smallest sequence (equivalently, the smallest concatenated string of the three-letter airport codes).

## Example 1

**Input:** `tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]`

**Output:** `["JFK","MUC","LHR","SFO","SJC"]`

**Explanation:** The directed flights form the chain JFK → MUC → LHR → SFO → SJC.

## Example 2

**Input:** `tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]`

**Output:** `["JFK","ATL","JFK","SFO","ATL","SFO"]`

**Explanation:** Starting JFK → SFO also permits an itinerary, but JFK → ATL is lexicographically smaller. The directed flights are:

| Departure | Available arrivals (one ticket each) |
| --- | --- |
| JFK | SFO, ATL |
| SFO | ATL |
| ATL | JFK, SFO |

## Constraints

- `1 <= len(tickets) <= 300`.
- Each ticket contains two distinct airport codes.
- Each code consists of exactly three uppercase English letters.
- All tickets together admit a valid itinerary starting at `JFK`.

Source: [LeetCode](https://leetcode.com/problems/reconstruct-itinerary/) · [public statement mirror](https://leetcode.doocs.org/en/lc/332/).
