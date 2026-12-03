# Run the tests from the repo root:
#   run 66
#   run 0066-plus-one
#   run 66 -v               # verbose output
#   run 66 -k <test_name>   # run only matching tests
#   run 66 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 66
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().plusOne([1, 2, 3]))
    # # expected: [1, 2, 4]
    pass
