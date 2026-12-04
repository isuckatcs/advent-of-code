import sys


def solve(barcode, length):
    for i in range(length):
        prev_char = None
        for j in range(i, len(barcode), length):
            char = barcode[j]
            if char == '?':
                continue

            if prev_char != None and prev_char != char:
                return False

            prev_char = char

    return True


def part1(barcodes):
    total = 0

    for barcode in barcodes:
        for length in range(1, len(barcode) + 1):
            if solve(barcode, length):
                total += length
                break

    return total


def part2(barcodes):
    return part1([''.join(barcodes)])


barcodes = [line.rstrip() for line in sys.stdin.readlines()]

print(part1(barcodes))
print(part2(barcodes))
