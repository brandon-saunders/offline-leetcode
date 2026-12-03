# Run the tests from the repo root:
#   run 210
#   run 0210-course-schedule-ii
#   run 210 -v               # verbose output
#   run 210 -k <test_name>   # run only matching tests
#   run 210 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 210
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findOrder(2, [[1, 0]]))
    # # expected: [0, 1] (any valid order)
    pass
