import sys
from collections import deque
from functools import reduce


def part1(manual):
    q = deque()
    seen = set()

    for src, dst in manual.items():
        if len(dst) < 4:
            q.append(src)
            seen.add(src)

    last = None
    while len(q) != 0:
        last = q.popleft()

        for adj in manual[last]:
            if not adj in seen:
                q.append(adj)
                seen.add(adj)

    return last


def dist(manual, p1, p2):
    q = deque([(p1, 0)])
    seen = set()

    while len(q) > 0:
        (c, d) = q.popleft()

        if c == p2:
            return d

        if c in seen:
            continue

        seen.add(c)
        for adj in manual[c]:
            q.append((adj, d + 1))

    return -1


def estimate_coord(manual, known_coords, target):
    candidate_coord_sets = []

    for i, (r, c) in known_coords.items():
        d = dist(manual, i, target)
        s = set()

        for i in range(0, d + 1):
            a, b = i, d - i
            s.add((r + a, c + b))
            s.add((r + a, c - b))
            s.add((r - a, c + b))
            s.add((r - a, c - b))

        candidate_coord_sets.append(s)

    return reduce(lambda s1, s2: s1.intersection(s2),
                  candidate_coord_sets, candidate_coord_sets[0])


def part2(manual):
    points = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026

    q = deque([1, 2, 3])
    seen = set()

    while len(q) > 0:
        cur = q.popleft()

        if cur in seen:
            continue

        seen.add(cur)

        for adj in manual[cur]:
            q.append(adj)

        cur_coords = estimate_coord(manual, points, cur)
        if len(cur_coords) != 1:
            continue

        test_points = points.copy()
        test_points[cur] = cur_coords.pop()

        target_coords = estimate_coord(manual, test_points, target)
        if len(target_coords) != 1:
            continue

        (r, c) = target_coords.pop()
        return "{},{}".format(r, c)

    return "-1,-1"


manual = {}

for line in sys.stdin.readlines():
    [raw_src, raw_dsts] = line.split('-')

    src = int(raw_src)
    for dst in [int(raw_dst) for raw_dst in raw_dsts.split(',')]:
        manual[src] = manual.get(src, []) + [dst]
        manual[dst] = manual.get(dst, []) + [src]


print(part1(manual))
print(part2(manual))
