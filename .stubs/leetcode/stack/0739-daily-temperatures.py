# Run the tests from the repo root:
#   run 739
#   run 0739-daily-temperatures
#   run 739 -v               # verbose output
#   run 739 -k <test_name>   # run only matching tests
#   run 739 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 739
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))
    # # expected: [1, 1, 4, 2, 1, 1, 0, 0]
    pass
