import sys
import heapq
from collections import deque
from operator import mul
from functools import reduce


def get_dists_to_shelters(area):
    q = deque()
    v = set()
    dists = [[0 for _ in line] for line in area]

    for i in range(0, len(area[0])):
        if area[-2][i] == 'S':
            q.append(((len(area) - 2, i), 0))

    while len(q):
        (pos, dist) = q.popleft()

        if pos in v:
            continue

        v.add(pos)

        r, c = pos
        dists[r][c] = dist

        for (dr, dc) in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            nr, nc = r + dr, c + dc

            if area[nr][nc] != '#':
                q.append(((nr, nc), dist + 1))

    return dists


def get_robots(area):
    robots = []

    for c in range(0, len(area[0])):
        if area[1][c] == '@':
            robots.append((1, c))

    return robots


def broadcast(area, robots):
    q = []
    v = set()
    dists = get_dists_to_shelters(area)

    heapq.heappush(q, (0, robots, 0))
    while len(q):
        (_, robots, steps) = heapq.heappop(q)

        state = str(robots)
        if state in v:
            continue

        v.add(state)

        if [area[r][c] for (r, c) in robots].count('S') == len(robots):
            return steps

        for (dr, dc) in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            new_robots = []

            for (r, c) in robots:
                nr, nc = r + dr, c + dc
                new_robots.append((nr, nc) if area[nr][nc] != '#' else (r, c))

            max_dist = max([dists[r][c] for (r, c) in new_robots])
            heapq.heappush(q, (max_dist + steps, new_robots, steps + 1))


def part1(areas):
    return reduce(mul, [sum([broadcast(area, [r]) for r in get_robots(area)]) for area in areas], 1)


def part2(areas):
    return reduce(mul, [broadcast(area, get_robots(area)) for area in areas], 1)


areas = [[]]

for line in sys.stdin.readlines():
    line = line.strip()

    if len(line) == 0:
        areas.append([])
        continue

    areas[-1].append(line)

print(part1(areas))
print(part2(areas))
