import fileinput
from collections import Counter

PUZZLE = "".join(fileinput.input()).strip()

COLORS = "roygbv"

def compute_distance(current, target):
    step = (target - current) % 6
    distance = 6 if step == 0 else step
    return distance

def part1(program: str) -> int:
    current = 0                   
    distance = 0
    for instruction in program:
        target = COLORS.index(instruction)
        distance += compute_distance(current, target)
        current = target
    return distance

def part2(program: str) -> int:
    current = 0
    total_distance = 0
    count = Counter(program)

    for _ in range(len(program)):
        max_distance = 0
        best_color = ""
        for color in count:
            if count[color] == 0:
                continue
            target = COLORS.index(color)
            distance = compute_distance(current, target)
            if distance > max_distance:
                max_distance = distance
                best_color = color
        total_distance += max_distance
        count[best_color] -= 1
        current = COLORS.index(best_color)
    return total_distance



assert part1("obbvb") == 16
assert part2("vrvbvg") == 33

print("Part 1:", part1(PUZZLE))
print("Part 2:", part2(PUZZLE))


