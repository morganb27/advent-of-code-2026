import fileinput

PUZZLE = [line.strip() for line in fileinput.input()]
TREES = set()
HEIGHT = len(PUZZLE)
WIDTH = len(PUZZLE[0])

PART_1 = 0
PART_2 = 0


for row, line in enumerate(PUZZLE):
    for col, char in enumerate(line):
        if char == "#":
            TREES.add((row, col))

# Part 1
for row, col in TREES:
    max_size = min(WIDTH - col, HEIGHT - row) - 1
    for size in range(1, max_size + 1):
        corners = [(row, col + size), (row + size, col), (row + size, col + size)]
        if all(corner in TREES for corner in corners):
            PART_1 += 1

# Part 2
for row, col in TREES:
    for next_row, next_col in TREES:
        if (row, col) == (next_row, next_col):
            continue
        delta_row, delta_col = next_row - row, next_col - col
        if (next_row + delta_col, next_col - delta_row) in TREES and (row + delta_col, col - delta_row) in TREES:
            PART_2 += 1


print("PART_1: ", PART_1)

# Chaque carré est trouvé 4 fois : une fois depuis chacun de ses coins.
print("PART_2:", PART_2//4)

