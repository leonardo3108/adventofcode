'''
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2

Summary:
 - Waypoints repeat forever in six colors: r o y g b v r o y g b v ...
 - The robot starts on a red waypoint.
 - The input is a program: a string of colors. For each color, the robot moves forward
   to the very next waypoint of that color (never staying where it is).
 - Part One: total distance traveled by the robot.

Solution:
 - Keep the robot's position as the index of its current color (0..5).
 - Distance to the next waypoint of color c is (index(c) - position) mod 6,
   or 6 when that is 0 (same color: a full lap).
 - Sum the distances.
'''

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


for program, expected in examples.items():
    result = travel(program)
    assert result == expected, f"{program}: got {result}, expected {expected}"

input_file = os.path.join(os.path.dirname(__file__), 'input-02.txt')
if not os.path.exists(input_file):
    print("input-02.txt not found; examples passed")
else:
    program = ''.join(open(input_file).read().split())
    print(f"Part One - Total distance traveled: {travel(program)}")
