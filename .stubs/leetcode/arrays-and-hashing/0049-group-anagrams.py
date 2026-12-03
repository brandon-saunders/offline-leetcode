# Run the tests from the repo root:
#   run 49
#   run 0049-group-anagrams
#   run 49 -v               # verbose output
#   run 49 -k <test_name>   # run only matching tests
#   run 49 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 49
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
    # # expected: [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']] (any order)
    pass
