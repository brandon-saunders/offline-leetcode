# Run the tests from the repo root:
#   run 131
#   run 0131-palindrome-partitioning
#   run 131 -v               # verbose output
#   run 131 -k <test_name>   # run only matching tests
#   run 131 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 131
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def partition(self, s: str) -> list[list[str]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().partition('aab'))
    # # expected: [['a', 'a', 'b'], ['aa', 'b']]
    pass
