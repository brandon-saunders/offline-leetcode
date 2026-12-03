# Run the tests from the repo root:
#   run 312
#   run 0312-burst-balloons
#   run 312 -v               # verbose output
#   run 312 -k <test_name>   # run only matching tests
#   run 312 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 312
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxCoins([3, 1, 5, 8]))
    # # expected: 167
    pass
