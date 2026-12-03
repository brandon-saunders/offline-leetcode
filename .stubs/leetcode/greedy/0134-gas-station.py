# Run the tests from the repo root:
#   run 134
#   run 0134-gas-station
#   run 134 -v               # verbose output
#   run 134 -k <test_name>   # run only matching tests
#   run 134 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 134
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().canCompleteCircuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))
    # # expected: 3
    pass
