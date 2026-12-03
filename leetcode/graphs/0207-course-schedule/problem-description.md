# 207. Course Schedule

Medium

Courses are numbered `0` through `numCourses - 1`. A pair `[a, b]` in `prerequisites` means that course `b` must be completed before course `a`.
Return whether it is possible to finish **all** courses while respecting these requirements.

## Examples

### Example 1
**Input:** `numCourses = 2, prerequisites = [[1,0]]`

**Output:** `True`

**Explanation:** Take course 0 before course 1.

### Example 2
**Input:** `numCourses = 2, prerequisites = [[1,0],[0,1]]`

**Output:** `False`

**Explanation:** Each course waits for the other, so neither can be taken first.

## Constraints

- `1 <= numCourses <= 2000`.
- `0 <= len(prerequisites) <= 5000`.
- Each prerequisite pair has two course labels in `[0, numCourses - 1]`.
- All pairs are distinct.

---

Sources: [LeetCode](https://leetcode.com/problems/course-schedule/) · [public statement mirror](https://leetcode.doocs.org/en/lc/207/). Statement and examples verified against the pinned public mirror.
