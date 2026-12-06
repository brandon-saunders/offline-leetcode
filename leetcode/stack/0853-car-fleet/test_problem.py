from fractions import Fraction
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('target', 'position', 'speed', 'expected'), [
    param(12, [10,8,0,5,3], [2,4,1,1,3], 3, id="example-1"),
    param(10, [3], [3], 1, id="example-2"),
    param(100, [0,2,4], [4,2,1], 1, id="example-3"),
    param(10, [0,5], [2,1], 1, id="meet-exactly-at-target", marks=hint("Both cars arrive at time 5. Meeting exactly at the target counts as one fleet, so equal times must merge.")),
    param(10, [0,5], [1,1], 2, id="equal-speeds-never-meet", marks=hint("Same speed means the gap never closes, so the cars stay 2 fleets.")),
    param(10, [8,0,4], [1,1,1], 3, id="unsorted-positions", marks=hint("Positions are not given in order; sort by position (closest to target first) before scanning.")),
    param(1000000, [0,1], [1000000,999999], 1, id="large-equal-times", marks=hint("Both arrival times are exactly 1, so the cars meet at the target and form one fleet.")),
    param(1000000, [0,1], [999999,999998], 1, id="close-times-merge", marks=hint("The rear car arrives about 10^-12 earlier, so it catches up. Compare times exactly (cross-multiply) rather than trusting rounded floats.")),
    param(1000000, [0,1], [999998,999999], 2, id="close-times-separate", marks=hint("The rear car arrives slightly later than the front car's time of exactly 1, so it never catches up.")),
])
def test_examples_equality_and_input_order(target, position, speed, expected):
    """Examples and edge cases: the three LeetCode examples plus cars that meet exactly at the target,
    equal speeds, unsorted positions, and near-equal arrival times at the 10^6 limits.

    - Sort cars by position from closest to the target to farthest, then compare each car's arrival time (target - position) / speed with the fleet ahead.
    - A car starts a new fleet only if its time is strictly greater than the fleet ahead. Equal times merge, because meeting at the target counts.
    - When a car merges, keep the fleet ahead's time. Replacing it with the faster car's time undercounts later fleets.
    """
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
    """Brute-force check: 250 random cases (seed 853) with targets 5-40, 1-7 cars, and speeds 1-10,
    compared against an exact event simulation of every catch-up. The Message line shows
    (target, position, speed).

    - Run the failing case in the -d debug block and list each car's arrival time in sorted order.
    - A slow car in front holds back every faster car behind it. Compare each car with the slowest fleet time seen so far, not with the car directly ahead.
    - Integer division (//) for arrival times merges cars that arrive at different times.
    """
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
    """Performance: 100,000 cars. All at speed 1 (100,000 separate fleets), then speeds chosen so every
    car arrives at the same time (1 fleet).

    - Sorting plus one pass is O(n log n). Simulating the cars step by step or comparing every pair is O(n^2) and times out.
    - In the second input every arrival time is equal, so all cars must merge. Use <= when deciding to merge.
    """
    solver = Solution()
    positions = list(range(100000))
    assert solver.carFleet(1000000, positions[:], [1] * 100000) == 100000
    assert solver.carFleet(100000, positions[:], [100000 - p for p in positions]) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
