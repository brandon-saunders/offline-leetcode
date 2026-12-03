# Run the tests from the repo root:
#   run 338
#   run 0338-counting-bits
#   run 338 -v               # verbose output
#   run 338 -k <test_name>   # run only matching tests
#   run 338 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 338
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def countBits(self, n: int) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().countBits(2))
    # # expected: [0, 1, 1]
    pass
