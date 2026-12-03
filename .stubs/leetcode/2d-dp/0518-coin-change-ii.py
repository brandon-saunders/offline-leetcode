# Run the tests from the repo root:
#   run 518
#   run 0518-coin-change-ii
#   run 518 -v               # verbose output
#   run 518 -k <test_name>   # run only matching tests
#   run 518 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 518
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().change(5, [1, 2, 5]))
    # # expected: 4
    pass
