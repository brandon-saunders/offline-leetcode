from fractions import Fraction
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_fleets(solver, target, position, speed, expected):
    check(lambda: solver.carFleet(target, position[:], speed[:]), expected,
          inputs={"target": target, "position": position, "speed": speed})


@pytest.mark.parametrize(('target', 'position', 'speed', 'expected'), [
    param(12, [10,8,0,5,3], [2,4,1,1,3], 3, id="example-1"),
    param(10, [3], [3], 1, id="example-2"),
    param(100, [0,2,4], [4,2,1], 1, id="example-3"),
    param(10, [0,5], [2,1], 1, id="meet-exactly-at-target"),
    param(10, [0,5], [1,1], 2, id="equal-speeds-never-meet"),
    param(10, [8,0,4], [1,1,1], 3, id="unsorted-positions"),
    param(1000000, [0,1], [1000000,999999], 1, id="large-equal-times"),
    param(1000000, [0,1], [999999,999998], 1, id="close-times-merge"),
    param(1000000, [0,1], [999998,999999], 2, id="close-times-separate"),
])
def test_examples_equality_and_input_order(target, position, speed, expected):
    """Examples and edge cases: the three LeetCode examples plus cars that meet exactly at the target,
    equal speeds, unsorted positions, and near-equal arrival times at the 10^6 limits."""
    check_fleets(Solution(), target, position, speed, expected)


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
    """Brute-force check: 250 random cases (seed 853) with targets 5-40, 1-7 cars, and speeds 1-10,
    compared against an exact event simulation of every catch-up."""
    rng = Random(853)
    solver = Solution()
    for _ in range(250):
        target = rng.randint(5, 40)
        count = rng.randint(1, min(7, target))
        position = rng.sample(range(target), count)
        speed = [rng.randint(1, 10) for _ in position]
        expected = event_oracle(target, position, speed)
        check_fleets(solver, target, position, speed, expected)


def test_maximum_car_count():
    """Performance: 100,000 cars. All at speed 1 (100,000 separate fleets), then speeds chosen so every
    car arrives at the same time (1 fleet)."""
    solver = Solution()
    positions = list(range(100000))
    check_fleets(solver, 1000000, positions, [1] * 100000, 100000)
    check_fleets(solver, 100000, positions, [100000 - p for p in positions], 1)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
