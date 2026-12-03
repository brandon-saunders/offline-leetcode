# Run the tests from the repo root:
#   run 1851
#   run 1851-minimum-interval-to-include-each-query
#   run 1851 -v               # verbose output
#   run 1851 -k <test_name>   # run only matching tests
#   run 1851 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1851
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().minInterval([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]))
    # # expected: [3, 3, 1, 4]
    pass
