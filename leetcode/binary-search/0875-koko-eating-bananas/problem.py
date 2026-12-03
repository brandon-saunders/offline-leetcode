# Run the tests from the repo root:
#   run 875
#   run 0875-koko-eating-bananas
#   run 875 -v               # verbose output
#   run 875 -k <test_name>   # run only matching tests
#   run 875 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 875
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().minEatingSpeed([3, 6, 7, 11], 8))
    # # expected: 4
    pass
