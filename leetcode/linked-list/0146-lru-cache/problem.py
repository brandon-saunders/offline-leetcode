# Run the tests from the repo root:
#   run 146
#   run 0146-lru-cache
#   run 146 -v               # verbose output
#   run 146 -k <test_name>   # run only matching tests
#   run 146 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 146
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class LRUCache:
    def __init__(self, capacity: int):
        raise NotImplementedError

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    # lru_cache = LRUCache(2)
    # lru_cache.put(1, 1)
    # lru_cache.put(2, 2)
    # print(lru_cache.get(1))
    # # expected: 1
    # lru_cache.put(3, 3)
    # print(lru_cache.get(2))
    # # expected: -1
    # lru_cache.put(4, 4)
    # print(lru_cache.get(1))
    # # expected: -1
    # print(lru_cache.get(3))
    # # expected: 3
    # print(lru_cache.get(4))
    # # expected: 4
    pass
