'''
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2

Summary:
 - Waypoints repeat forever in six colors: r o y g b v r o y g b v ...
 - The robot starts on a red waypoint.
 - The input is a program: a string of colors. For each color, the robot moves forward
   to the very next waypoint of that color (never staying where it is).
 - Part One: total distance traveled by the robot.
 - Part Two: rearrange the program so that, at every step, the robot uses the remaining
   color that makes it travel the furthest; give the total distance.

Solution:
 - Keep the robot's position as the index of its current color (0..5).
 - Distance to the next waypoint of color c is (index(c) - position) mod 6,
   or 6 when that is 0 (same color: a full lap).
 - Part One: sum the distances in the given order.
 - Part Two (greedy rearrangement):
   - The order of the colors can change, but the multiset of colors cannot:
     we only need to know how many of each color are left (collections.Counter).
   - From the current color, the distance to each color depends only on how far
     behind it is in the cycle r o y g b v. Standing on orange, for example:
         o -> 6  (same color: a full lap)
         r -> 5  (1 color behind)
         v -> 4  (2 behind)
         b -> 3  (3 behind)
         g -> 2  (4 behind)
         y -> 1  (5 behind: the very next waypoint)
     In general: k colors behind = distance 6 - k.
   - So "the color that moves the robot the furthest" is found by walking
     backwards in the cycle, starting from the current color itself (k = 0, 1, ..., 5),
     and picking the first color that still has instructions left.
   - Use that color, decrement its count, move the robot onto it, and repeat
     until every instruction has been placed.
   - The rearranged program is then measured with the same travel() from Part One.
   - Example rybryb, starting on red:
         on r: r left? yes -> r (6)       remaining: r1 y2 b2
         on r: r left? yes -> r (6)       remaining: y2 b2
         on r: r? no, v? no, b? yes -> b (4)
         on b: b left? yes -> b (6)       remaining: y2
         on b: b? g? no, y? yes -> y (4)
         on y: y left? yes -> y (6)
     rearranged = rrbbyy, total = 6+6+4+6+4+6 = 32
'''

from collections import Counter
import os

COLORS = 'roygbv'

examples = {
    'obbvb': 16,
    'roygbv': 11,
    'vbgyor': 30,
    'vvvvvv': 35,
}


def travel(program):
    position = 0  # starts at red
    distance = 0
    for color in program:
        target = COLORS.index(color)
        step = (target - position) % len(COLORS) or len(COLORS)
        distance += step
        position = target
    return distance


examples_two = {
    'rybryb': 32,
    'vrvbvg': 33,
    'groovyyoyo': 55,
    'roygbvroygbvroygbv': 103,
}


def rearrange(program):
    '''Greedy: at each step, use the available color that moves the robot the furthest.'''
    remaining = Counter(program)  # how many instructions of each color are still unused
    position = 0                  # index in COLORS of the robot's current color; starts at red
    rearranged = []
    for _ in range(len(program)):  # place one instruction per step
        # A color `back` positions behind the current one is at distance 6 - back.
        # So back = 0 (same color) is distance 6, back = 1 is 5, ..., back = 5 is 1:
        # the first available color in this loop is the furthest one.
        for back in range(len(COLORS)):
            color = COLORS[(position - back) % len(COLORS)]
            if remaining[color]:
                remaining[color] -= 1           # consume that instruction
                rearranged.append(color)
                position = COLORS.index(color)  # the robot is now on that color
                break
    return ''.join(rearranged)


for program, expected in examples.items():
    result = travel(program)
    assert result == expected, f"{program}: got {result}, expected {expected}"

assert rearrange('rybryb') == 'rrbbyy'
assert rearrange('vrvbvg') == 'rvvvbg'
for program, expected in examples_two.items():
    result = travel(rearrange(program))
    assert result == expected, f"{program} (rearranged): got {result}, expected {expected}"

input_file = os.path.join(os.path.dirname(__file__), 'input-02.txt')
if not os.path.exists(input_file):
    print("input-02.txt not found; examples passed")
else:
    program = ''.join(open(input_file).read().split())
    print(f"Part One - Total distance traveled: {travel(program)}")
    print(f"Part Two - Total distance with the rearranged program: {travel(rearrange(program))}")
