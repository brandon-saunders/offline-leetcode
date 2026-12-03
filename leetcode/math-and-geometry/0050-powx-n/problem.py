# Run the tests from the repo root:
#   run 50
#   run 0050-powx-n
#   run 50 -v               # verbose output
#   run 50 -k <test_name>   # run only matching tests
#   run 50 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 50
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def myPow(self, x: float, n: int) -> float:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().myPow(2.0, 10))
    # # expected: 1024.0
    pass
