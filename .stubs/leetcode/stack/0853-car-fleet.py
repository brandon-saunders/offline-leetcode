# Run the tests from the repo root:
#   run 853
#   run 0853-car-fleet
#   run 853 -v               # verbose output
#   run 853 -k <test_name>   # run only matching tests
#   run 853 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 853
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]))
    # # expected: 3
    pass
