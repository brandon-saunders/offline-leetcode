# Run the tests from the repo root:
#   run 242
#   run 0242-valid-anagram
#   run 242 -v               # verbose output
#   run 242 -k <test_name>   # run only matching tests
#   run 242 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 242
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isAnagram('anagram', 'nagaram'))
    # # expected: True
    pass
