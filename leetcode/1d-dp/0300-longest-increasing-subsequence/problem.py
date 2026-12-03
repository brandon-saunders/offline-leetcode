# Run the tests from the repo root:
#   run 300
#   run 0300-longest-increasing-subsequence
#   run 300 -v               # verbose output
#   run 300 -k <test_name>   # run only matching tests
#   run 300 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 300
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]))
    # # expected: 4
    pass
