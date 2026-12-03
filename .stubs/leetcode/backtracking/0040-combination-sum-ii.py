# Run the tests from the repo root:
#   run 40
#   run 0040-combination-sum-ii
#   run 40 -v               # verbose output
#   run 40 -k <test_name>   # run only matching tests
#   run 40 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 40
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().combinationSum2([10, 1, 2, 7, 6, 1, 5], 8))
    # # expected: [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    pass
