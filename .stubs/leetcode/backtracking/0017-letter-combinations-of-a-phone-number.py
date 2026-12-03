# Run the tests from the repo root:
#   run 17
#   run 0017-letter-combinations-of-a-phone-number
#   run 17 -v               # verbose output
#   run 17 -k <test_name>   # run only matching tests
#   run 17 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 17
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().letterCombinations('23'))
    # # expected: ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'] (any order)
    pass
