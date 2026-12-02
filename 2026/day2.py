import sys

PATTERN = "roygbv"


def part1(program):
    pos = 0
    dist = 0
    for i in program:
        new_pos = (PATTERN * 2).index(i, pos + 1)
        dist += new_pos - pos
        pos = new_pos % len(PATTERN)

    return dist


def part2(program):
    cnt = [program.count(color) for color in PATTERN]

    rearranged_program = PATTERN[0] * cnt[0]
    for i in range(len(cnt) - 1, 0, -1):
        rearranged_program += PATTERN[i] * cnt[i]

    return part1(rearranged_program)


program = sys.stdin.readline()

print(part1(program))
print(part2(program))
