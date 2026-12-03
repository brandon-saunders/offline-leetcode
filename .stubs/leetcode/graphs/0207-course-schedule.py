# Run the tests from the repo root:
#   run 207
#   run 0207-course-schedule
#   run 207 -v               # verbose output
#   run 207 -k <test_name>   # run only matching tests
#   run 207 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 207
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().canFinish(2, [[1, 0]]))
    # # expected: True
    pass
