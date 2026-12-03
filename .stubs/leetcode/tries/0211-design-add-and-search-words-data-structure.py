# Run the tests from the repo root:
#   run 211
#   run 0211-design-add-and-search-words-data-structure
#   run 211 -v               # verbose output
#   run 211 -k <test_name>   # run only matching tests
#   run 211 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 211
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class WordDictionary:
    def __init__(self):
        raise NotImplementedError

    def addWord(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # word_dictionary = WordDictionary()
    # word_dictionary.addWord('bad')
    # word_dictionary.addWord('dad')
    # word_dictionary.addWord('mad')
    # print(word_dictionary.search('pad'))
    # # expected: False
    # print(word_dictionary.search('bad'))
    # # expected: True
    # print(word_dictionary.search('.ad'))
    # # expected: True
    # print(word_dictionary.search('b..'))
    # # expected: True
    pass
