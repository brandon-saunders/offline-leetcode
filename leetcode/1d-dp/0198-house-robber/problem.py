# Run the tests from the repo root:
#   run 198
#   run 0198-house-robber
#   run 198 -v               # verbose output
#   run 198 -k <test_name>   # run only matching tests
#   run 198 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 198
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def rob(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().rob([1, 2, 3, 1]))
    # # expected: 4
    pass
