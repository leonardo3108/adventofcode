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

--- Part Two ---
Summary:
 - Same map, but now squares may be rotated at any angle (corners still on trees).

Solution:
 - Positions are (row, col). Take any two trees p and q as one side of a square:
   the side vector is v = q - p = (dr, dc).
 - Turning v by 90 degrees gives w = (dc, -dr). The square built on that side
   has corners p, p + v, p + w and p + v + w. With v = (0, 1) (a horizontal side
   pointing right), w = (1, 0) points down: exactly the Part One case.
 - Counting each square only once: a square has four directed sides, v, w, -v, -w,
   each one a 90-degree turn of the previous. Exactly one of them points
   "right, and down or flat": dc > 0 and dr >= 0. Only that side is used.
     - For every pair of trees, orient it so that v satisfies dc > 0 and dr >= 0
       (swap p and q if needed; skip vertical pairs, dc == 0).
     - Then check whether p + w and q + w are trees.
   Among the two sides of a square that point along that same direction, only
   one has the square on its w side, so each square is found exactly once.
 - The map has ~1400 trees, so ~1 million pairs: fast enough in plain Python.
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


def count_rotated_squares(grid):
    lines = grid.strip().split('\n')
    trees = [(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == '#']
    tree_set = set(trees)

    squares = 0
    for p, q in combinations(trees, 2):
        dr, dc = q[0] - p[0], q[1] - p[1]
        # orient the side so that it points right, and down or flat
        if dc < 0 or (dc == 0 and dr < 0):
            p, q = q, p
            dr, dc = -dr, -dc
        if dc == 0:  # vertical side: the square is counted by another side
            continue
        if dr < 0:   # points right and up: not the side that counts this square
            continue
        wr, wc = dc, -dr  # v turned by 90 degrees
        if (p[0] + wr, p[1] + wc) in tree_set and (q[0] + wr, q[1] + wc) in tree_set:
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

examples_two = {
    '#...#\n.....\n.....\n.....\n#...#': 1,
    '.#...\n....#\n.....\n#....\n...#.': 1,
    '..#..\n.....\n#...#\n.....\n..#..': 1,
    '....#..\n.......\n#......\n.......\n......#\n.......\n..#....': 1,
    '#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#': 6,
    '..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..': 6,
    '#.###\n.##.#\n##.##\n.#.#.\n.##.#': 5,
    '\n'.join(['#######'] * 7): 196,
}

for grid, expected in examples_two.items():
    result = count_rotated_squares(grid)
    assert result == expected, f"\n{grid}\ngot {result}, expected {expected} (rotated)"

input_file = os.path.join(os.path.dirname(__file__), 'input-03.txt')
if not os.path.exists(input_file):
    print("input-03.txt not found; examples passed")
else:
    grid = open(input_file).read()
    print(f"Part One - Number of squares: {count_squares(grid)}")
    print(f"Part Two - Number of squares at any rotation: {count_rotated_squares(grid)}")
