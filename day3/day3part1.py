import os

forest_map = []
capture_points = set()

with open("day3part1-puzzle.txt", "r", encoding="utf-8") as f:
    for line in f:
        row = list(line.strip())
        forest_map.append(row)

# Capture all points
for r, row in enumerate(forest_map):
    for c, col in enumerate(row):
        if col == "#":
            capture_points.add((r, c))

# Count squares: each tree is a possible top-left corner
size = len(forest_map)
squares = 0

for r, c in capture_points:
    for k in range(1, size):
        if (r, c + k) in capture_points and (r + k, c) in capture_points and (r + k, c + k) in capture_points:
            squares += 1

print(squares)