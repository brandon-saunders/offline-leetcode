# Run the tests from the repo root:
#   run 7
#   run 0007-reverse-integer
#   run 7 -v               # verbose output
#   run 7 -k <test_name>   # run only matching tests
#   run 7 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 7
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def reverse(self, x: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().reverse(123))
    # # expected: 321
    pass
