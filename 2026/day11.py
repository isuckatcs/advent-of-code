import sys


def part1(insns):
    acc = 2026

    for insn in insns:
        if len(insn) > 5:
            cnd = int(insn[-1])
            if insn[-2] == '<' and acc >= cnd:
                continue
            elif insn[-2] == '>' and acc <= cnd:
                continue

        if insn[3] == '+':
            acc += int(insn[4])
        else:
            acc = int(insn[2]) - acc

    return acc


def part2(insns):
    intervals = [(2026, 2026)]

    for insn in reversed(insns):
        new_intervals = []

        for (f, t) in intervals:
            if insn[3] == '+':
                new_interval = (f - int(insn[4]), t - int(insn[4]))
            else:
                new_interval = (int(insn[2]) - t, int(insn[2]) - f)

            if len(insn) > 5:
                cnd = int(insn[-1])
                (nf, nt) = new_interval

                if insn[-2] == '<':
                    if nf < cnd:
                        new_intervals.append((nf, min(cnd - 1, nt)))
                    if t >= cnd:
                        new_intervals.append((max(f, cnd), t))

                if insn[-2] == '>':
                    if f <= cnd:
                        new_intervals.append((f, min(cnd, t)))
                    if nt > cnd:
                        new_intervals.append((max(nf, cnd), nt))
            else:
                new_intervals.append(new_interval)

        intervals = []
        for (f, t) in sorted(new_intervals):
            if len(intervals) > 0 and f <= intervals[-1][1] + 1:
                intervals[-1] = (min(f, intervals[-1][0]),
                                 max(intervals[-1][1], t))
            else:
                intervals.append((f, t))

    return sum([t - f + 1 for (f, t) in intervals])


insns = [line.strip().split() for line in sys.stdin.readlines()]

print(part1(insns))
print(part2(insns))
