'''
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1

Summary:
 - The input is a list of container IDs, one per line.
 - Part One: find the three IDs that appear most often and multiply them.

Solution:
 - Count how many times each ID appears (collections.Counter).
 - Take the three most common IDs and multiply them together.
'''

from collections import Counter
from math import prod
import os

input = '''
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''

input_file = os.path.join(os.path.dirname(__file__), 'input-01.txt')
if os.path.exists(input_file):
    input = open(input_file).read()
else:
    print("input-01.txt not found, using the example (expected 186276)")

ids = [int(line) for line in input.split()]
counts = Counter(ids)
top_three = counts.most_common(3)
# print(top_three)

print(f"Part One - Product of the three most common IDs: {prod(id for id, _ in top_three)}")
