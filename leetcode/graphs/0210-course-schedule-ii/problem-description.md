# 210. Course Schedule II

Medium

Courses have labels `0` through `numCourses - 1`. Each pair `[a,b]` in `prerequisites` requires completing course `b` before course `a`.
Return a list containing all courses in a legal completion order. **Any valid order is accepted.** If completing every course is impossible, return `[]`.

## Examples

### Example 1
**Input:** `numCourses = 2, prerequisites = [[1,0]]`

**Output:** `[0,1]`

### Example 2
**Input:** `numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]`

**Output:** `[0,2,1,3]`

**Explanation:** Course 0 must precede 1 and 2, and both must precede 3. `[0,1,2,3]` is also valid.

### Example 3
**Input:** `numCourses = 1, prerequisites = []`

**Output:** `[0]`

## Constraints

- `1 <= numCourses <= 2000`.
- `0 <= len(prerequisites) <= numCourses * (numCourses - 1)`.
- Each pair contains two different labels in `[0, numCourses - 1]`.
- All prerequisite pairs are distinct.

---

Sources: [LeetCode](https://leetcode.com/problems/course-schedule-ii/) · [public statement mirror](https://leetcode.doocs.org/en/lc/210/). Statement and examples verified against the pinned public mirror.
