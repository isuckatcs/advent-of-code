import sys
from math import ceil, sqrt


def get_letter(seed, n):
    if n <= len(seed):
        return seed[n - 1]

    tail_length = n - len(seed)
    step = int(ceil((-1 + sqrt(1 + 8 * tail_length)) / 2))
    offset = tail_length - ((step - 1) * (step)) // 2 - 1

    return get_letter(seed, (2 * step - 1) - offset)


def part1(seed, start, length):
    return "".join([get_letter(seed, i) for i in range(start, start + length)])


def part2(seed, start, length):
    return part1(seed, start + 100000000000000, length)


data = [line.strip().split(": ")[1] for line in sys.stdin.readlines()]

seed, start, length = data[0], int(data[1]), int(data[2])

print(part1(seed, start, length))
print(part2(seed, start, length))
