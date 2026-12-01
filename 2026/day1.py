import sys
from functools import reduce


def inventory(ids):
    cnt = {}
    for i in ids:
        cnt[i] = cnt.get(i, 0) + 1

    return sorted(cnt.items(), key=lambda e: e[1], reverse=True)


def part1(ids):
    return reduce(lambda r, i: r * i[0], inventory(ids)[:3], 1)


def part2(ids):
    return reduce(lambda r, i: r * i[0], inventory(ids)[-3:], 1)


ids = [int(line) for line in sys.stdin.readlines()]

print(part1(ids))
print(part2(ids))
