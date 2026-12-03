# Run the tests from the repo root:
#   run 90
#   run 0090-subsets-ii
#   run 90 -v               # verbose output
#   run 90 -k <test_name>   # run only matching tests
#   run 90 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 90
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().subsetsWithDup([1, 2, 2]))
    # # expected: [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    pass
