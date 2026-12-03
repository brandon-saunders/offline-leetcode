# Run the tests from the repo root:
#   run 56
#   run 0056-merge-intervals
#   run 56 -v               # verbose output
#   run 56 -k <test_name>   # run only matching tests
#   run 56 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 56
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().merge([[1, 3], [2, 6], [8, 10], [15, 18]]))
    # # expected: [[1, 6], [8, 10], [15, 18]] (any order)
    pass
