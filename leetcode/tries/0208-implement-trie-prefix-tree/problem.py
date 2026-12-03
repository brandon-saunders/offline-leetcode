# Run the tests from the repo root:
#   run 208
#   run 0208-implement-trie-prefix-tree
#   run 208 -v               # verbose output
#   run 208 -k <test_name>   # run only matching tests
#   run 208 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 208
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Trie:
    def __init__(self):
        raise NotImplementedError

    def insert(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def startsWith(self, prefix: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # trie = Trie()
    # trie.insert('apple')
    # print(trie.search('apple'))
    # # expected: True
    # print(trie.search('app'))
    # # expected: False
    # print(trie.startsWith('app'))
    # # expected: True
    # trie.insert('app')
    # print(trie.search('app'))
    # # expected: True
    pass
