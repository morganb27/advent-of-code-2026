import fileinput

PUZZLE = [line.strip() for line in fileinput.input()]

PART_1 = 0
PART_2 = 0

def is_valid(barcode: str, p: int):
    seen = {}
    for i, char in enumerate(barcode):
        pos = i % p
        if char == "?":
            continue

        if pos not in seen:
            seen[pos] = char
        elif pos in seen and seen[pos] != char:
            return False
    return True

# Part 1
for barcode in PUZZLE:
    for p in range(1, len(barcode) + 1):
        if is_valid(barcode, p):
            PART_1 += p
            break

# Part 2
joined_barcodes = "".join(PUZZLE)
for p in range(1, len(joined_barcodes) + 1):
    if is_valid(joined_barcodes, p):
        PART_2 = p
        break



print("PART_1:", PART_1)
print("PART_2", PART_2)