import sys
import re
import z3


def part1(model):
    return "{},{}".format(model[z3.Real('SHOVELx')], model[z3.Real('SHOVELy')])


def part2(model):
    return "{},{}".format(model[z3.Real('Xx')], model[z3.Real('Xy')])


solver = z3.Solver()

for line in sys.stdin.readlines():
    if match := re.search("([A-Z]+).*at ([0-9]+),([0-9]+)", line):
        (n, r, c) = match.groups()
        (nx, ny) = z3.Real(n + 'x'), z3.Real(n + 'y')

        solver.add(nx == int(r))
        solver.add(ny == int(c))

    elif match := re.search("([A-Z]+).*([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)", line):
        (n, r, c, o) = match.groups()

        (nx, ny) = z3.Real(n + 'x'), z3.Real(n + 'y')
        (ox, oy) = z3.Real(o + 'x'), z3.Real(o + 'y')

        solver.add(nx == ox + int(r))
        solver.add(ny == oy + int(c))

    elif match := re.search("([A-Z]+).*between ([A-Z]+) and ([A-Z]+)", line):
        (n, f, s) = match.groups()

        (nx, ny) = z3.Real(n + 'x'), z3.Real(n + 'y')
        (fx, fy) = z3.Real(f + 'x'), z3.Real(f + 'y')
        (sx, sy) = z3.Real(s + 'x'), z3.Real(s + 'y')

        solver.add(2 * nx == fx + sx)
        solver.add(2 * ny == fy + sy)


solver.check()

model = solver.model()

print(part1(model))
print(part2(model))
