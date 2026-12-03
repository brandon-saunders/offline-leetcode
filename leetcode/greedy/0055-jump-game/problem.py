# Run the tests from the repo root:
#   run 55
#   run 0055-jump-game
#   run 55 -v               # verbose output
#   run 55 -k <test_name>   # run only matching tests
#   run 55 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 55
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().canJump([2, 3, 1, 1, 4]))
    # # expected: True
    pass
