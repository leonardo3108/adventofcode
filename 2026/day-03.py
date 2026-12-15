'''
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3

Summary:
 - The input is a grid map: '#' is a tree, '.' is ground.
 - Part One: count the grid-aligned squares (sides parallel to the grid, any size
   from 1 up) whose four corners are all trees.

Solution:
 - Store the tree positions in a set, and group the columns of the trees by row.
 - Every square has a top side: two trees on the same row, at columns c1 < c2.
   Its size is s = c2 - c1, so the bottom corners must be at row r + s,
   columns c1 and c2.
 - For each row, for each pair of trees in that row, check whether both bottom
   corners are trees. Each square is counted exactly once, by its top side.
'''

from itertools import combinations
import os


def count_squares(grid):
    lines = grid.strip().split('\n')
    trees = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == '#'}
    rows = [[c for c, ch in enumerate(line) if ch == '#'] for line in lines]

    squares = 0
    for r, columns in enumerate(rows):
        for c1, c2 in combinations(columns, 2):  # columns are increasing, so c1 < c2
            s = c2 - c1
            if (r + s, c1) in trees and (r + s, c2) in trees:
                squares += 1
    return squares


examples = {
    '#...#\n.....\n.....\n.....\n#...#': 1,
    '.#..#\n.....\n.....\n.#..#\n.....': 1,
    '.....\n.....\n.##..\n.##..\n.....': 1,
    '#.###\n.##.#\n##.##\n.#.#.\n.##.#': 1,
    '#..#\n.##.\n.##.\n#..#': 2,
    '#...#\n.....\n..#.#\n.....\n#.#.#': 2,
    '#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#': 2,
    '.##..\n.##.#\n.....\n#.##.\n..##.': 2,
    '#.#.#\n.....\n#.#.#\n.....\n#.#.#': 5,
    '#####\n#####\n#####\n#####\n#####': 30,
}

for grid, expected in examples.items():
    result = count_squares(grid)
    assert result == expected, f"\n{grid}\ngot {result}, expected {expected}"

input_file = os.path.join(os.path.dirname(__file__), 'input-03.txt')
if not os.path.exists(input_file):
    print("input-03.txt not found; examples passed")
else:
    print(f"Part One - Number of squares: {count_squares(open(input_file).read())}")
