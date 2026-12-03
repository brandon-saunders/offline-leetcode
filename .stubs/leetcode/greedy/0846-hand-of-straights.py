# Run the tests from the repo root:
#   run 846
#   run 0846-hand-of-straights
#   run 846 -v               # verbose output
#   run 846 -k <test_name>   # run only matching tests
#   run 846 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 846
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isNStraightHand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3))
    # # expected: True
    pass
