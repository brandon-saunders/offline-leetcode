from fractions import Fraction
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('target', 'position', 'speed', 'expected'), [
    (12, [10,8,0,5,3], [2,4,1,1,3], 3),
    (10, [3], [3], 1), (100, [0,2,4], [4,2,1], 1),
    (10, [0,5], [2,1], 1), (10, [0,5], [1,1], 2),
    (10, [8,0,4], [1,1,1], 3),
    (1000000, [0,1], [1000000,999999], 1),
    (1000000, [0,1], [999999,999998], 1),
    (1000000, [0,1], [999998,999999], 2),
])
def test_examples_equality_and_input_order(target, position, speed, expected):
    assert Solution().carFleet(target, position[:], speed[:]) == expected


def event_oracle(target, position, speed):
    # Simulate exact catch events, retaining each fleet's front and speed.
    fleets = sorted([(Fraction(p), Fraction(v)) for p, v in zip(position, speed)])
    while True:
        events = []
        for i in range(len(fleets) - 1):
            back_pos, back_speed = fleets[i]
            front_pos, front_speed = fleets[i + 1]
            if back_speed > front_speed:
                delay = (front_pos - back_pos) / (back_speed - front_speed)
                meeting_position = front_pos + front_speed * delay
                if meeting_position <= target:
                    events.append((delay, i))
        if not events:
            return len(fleets)
        delay, index = min(events)
        fleets = [(p + v * delay, v) for p, v in fleets]
        # The trailing fleet adopts the leading fleet; later zero-delay events
        # handle simultaneous multi-fleet meetings.
        del fleets[index]


def test_generated_cars_against_collision_simulation():
    rng = Random(853)
    solver = Solution()
    for _ in range(250):
        target = rng.randint(5, 40)
        count = rng.randint(1, min(7, target))
        position = rng.sample(range(target), count)
        speed = [rng.randint(1, 10) for _ in position]
        expected = event_oracle(target, position, speed)
        assert solver.carFleet(target, position[:], speed[:]) == expected, (target, position, speed)


def test_maximum_car_count():
    solver = Solution()
    positions = list(range(100000))
    assert solver.carFleet(1000000, positions[:], [1] * 100000) == 100000
    assert solver.carFleet(100000, positions[:], [100000 - p for p in positions]) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
