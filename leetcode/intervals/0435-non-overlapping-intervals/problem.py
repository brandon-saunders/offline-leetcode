# Run the tests from the repo root:
#   run 435
#   run 0435-non-overlapping-intervals
#   run 435 -v               # verbose output
#   run 435 -k <test_name>   # run only matching tests
#   run 435 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 435
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]))
    # # expected: 1
    pass
