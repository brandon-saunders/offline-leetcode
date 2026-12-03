# Run the tests from the repo root:
#   run 981
#   run 0981-time-based-key-value-store
#   run 981 -v               # verbose output
#   run 981 -k <test_name>   # run only matching tests
#   run 981 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 981
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class TimeMap:
    def __init__(self):
        raise NotImplementedError

    def set(self, key: str, value: str, timestamp: int) -> None:
        raise NotImplementedError

    def get(self, key: str, timestamp: int) -> str:
        raise NotImplementedError


if __name__ == "__main__":
    # time_map = TimeMap()
    # time_map.set('foo', 'bar', 1)
    # print(time_map.get('foo', 1))
    # # expected: 'bar'
    # print(time_map.get('foo', 3))
    # # expected: 'bar'
    # time_map.set('foo', 'bar2', 4)
    # print(time_map.get('foo', 4))
    # # expected: 'bar2'
    # print(time_map.get('foo', 5))
    # # expected: 'bar2'
    pass
