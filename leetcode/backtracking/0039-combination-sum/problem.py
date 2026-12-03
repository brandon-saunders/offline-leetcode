# Run the tests from the repo root:
#   run 39
#   run 0039-combination-sum
#   run 39 -v               # verbose output
#   run 39 -k <test_name>   # run only matching tests
#   run 39 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 39
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().combinationSum([2, 3, 6, 7], 7))
    # # expected: [[2, 2, 3], [7]] (any order)
    pass
