# Run the tests from the repo root:
#   run 424
#   run 0424-longest-repeating-character-replacement
#   run 424 -v               # verbose output
#   run 424 -k <test_name>   # run only matching tests
#   run 424 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 424
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().characterReplacement('ABAB', 2))
    # # expected: 4
    pass
