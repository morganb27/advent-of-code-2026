import fileinput
from collections import Counter

PUZZLE = [line.strip() for line in fileinput.input()]

COUNT = Counter(PUZZLE)

a, b, c, *_, x, y, z = [int(value) for value, _ in COUNT.most_common()]
PART_1 = a * b * c
PART_2 = x * y * z

print("PART 1:", PART_1)
print("PART 2:", PART_2)