# Run the tests from the repo root:
#   run 78
#   run 0078-subsets
#   run 78 -v               # verbose output
#   run 78 -k <test_name>   # run only matching tests
#   run 78 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 78
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().subsets([1, 2, 3]))
    # # expected: [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]] (any order)
    pass
