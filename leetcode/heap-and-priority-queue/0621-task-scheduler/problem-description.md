# 621. Task Scheduler

Medium

Each entry in `tasks` is a CPU task labeled with an uppercase letter. An interval can execute one task or be idle. You may reorder the tasks, but two executions with the same label must have at least `n` intervening intervals.

Return the minimum number of intervals needed to complete every task.

### Example 1

**Input:** `tasks = ["A","A","A","B","B","B"], n = 2`

**Output:** `8`

**Explanation:** One valid schedule is A, B, idle, A, B, idle, A, B.

### Example 2

**Input:** `tasks = ["A","C","A","B","D","B"], n = 1`

**Output:** `6`

**Explanation:** One valid schedule is A, B, C, D, A, B; no idle interval is necessary.

### Example 3

**Input:** `tasks = ["A","A","A","B","B","B"], n = 3`

**Output:** `10`

**Explanation:** One valid schedule is A, B, idle, idle, A, B, idle, idle, A, B.

## Constraints

- `1 <= len(tasks) <= 10^4`
- Each task is an uppercase English letter.
- `0 <= n <= 100`

Source: [LeetCode](https://leetcode.com/problems/task-scheduler/) · [public statement mirror](https://leetcode.doocs.org/en/lc/621/).
