# Run the tests from the repo root:
#   run 329
#   run 0329-longest-increasing-path-in-a-matrix
#   run 329 -v               # verbose output
#   run 329 -k <test_name>   # run only matching tests
#   run 329 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 329
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]))
    # # expected: 4
    pass
