import sys


def part1(grid):
    cnt = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            for w in range(1, cols):
                rw = r + w
                cw = c + w

                if rw >= rows or cw >= cols:
                    break

                if grid[r][c] == grid[rw][c] == grid[r][cw] == grid[rw][cw] == '#':
                    cnt += 1
    return cnt


def part2(grid):
    points = set()
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '#':
                points.add((r, c))

    squares = []
    for start in points:
        for end in points:
            if start == end or start[0] > end[0] or start[1] > end[1]:
                continue

            # rotate the line segment between 'start' and 'end' by 90 degrees around its center #
            cr = (start[0] + end[0]) / 2
            cc = (start[1] + end[1]) / 2

            nstart = (cr - (start[1] - cc), cc + (start[0] - cr))
            nend = (cr - (end[1] - cc), cc + (end[0] - cr))
            #                                                                                   #

            if nstart in points and nend in points:
                square = set([start, end, nstart, nend])
                if squares.count(square) == 0:
                    squares.append(square)

    return len(squares)


grid = [line.rstrip() for line in sys.stdin.readlines()]

print(part1(grid))
print(part2(grid))
