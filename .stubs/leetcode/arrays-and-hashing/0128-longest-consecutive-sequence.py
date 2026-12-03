# Run the tests from the repo root:
#   run 128
#   run 0128-longest-consecutive-sequence
#   run 128 -v               # verbose output
#   run 128 -k <test_name>   # run only matching tests
#   run 128 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 128
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().longestConsecutive([100, 4, 200, 1, 3, 2]))
    # # expected: 4
    pass
