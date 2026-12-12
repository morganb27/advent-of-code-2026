import fileinput

PUZZLE = [line.strip() for line in fileinput.input()]
TREES = set()
HEIGHT = len(PUZZLE)
WIDTH = len(PUZZLE[0])

PART_1 = 0


for row, line in enumerate(PUZZLE):
    for col, char in enumerate(line):
        if char == "#":
            TREES.add((row, col))

print(TREES)


for row, col in TREES:
    max_size = min(WIDTH - col, HEIGHT - row) - 1
    print((row, col))
    print(max_size)
    for size in range(1, max_size + 1):
        corners = [(row, col + size), (row + size, col), (row + size, col + size)]
        if all(corner in TREES for corner in corners):
            PART_1 += 1
            print("square for", (row, col))
            print("size", size)
            print((row, col + size), (row + size, col), (row + size, col + size))

print("PART_1: ", PART_1)

