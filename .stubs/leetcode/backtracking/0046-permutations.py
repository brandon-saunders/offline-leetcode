# Run the tests from the repo root:
#   run 46
#   run 0046-permutations
#   run 46 -v               # verbose output
#   run 46 -k <test_name>   # run only matching tests
#   run 46 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 46
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().permute([1, 2, 3]))
    # # expected: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]] (any order)
    pass
