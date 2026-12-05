import sys
from collections import deque
from functools import reduce


def press(display, button: str):
    if button[1] == '*':
        return display * int(button[2:-1])

    if button[1] == '/':
        return display // int(button[2:-1])

    if button[1] == 'o':
        return int(oct(display)[2:])

    if button[1] == 'b':
        return display // 10

    if button.find("->") != -1:
        [lhs, rhs] = button.split("->")
        return int(str(display).replace(lhs[1:], rhs[:-1]))

    return display * 10 + int(button[1:-1])


def solve(buttons, press_limit):
    numbers = set()

    q = deque([(0, 0)])
    while len(q):
        (display, buttons_pressed) = q.popleft()

        if display / 10 >= 1000:
            continue

        if display in numbers:
            continue

        numbers.add(display)

        if buttons_pressed == press_limit:
            continue

        for button in buttons:
            q.append((press(display, button), buttons_pressed + 1))

    return reduce(lambda a, b: a + b, numbers, 0)


def part1(buttons):
    return solve(buttons, 3)


def part2(buttons):
    return solve(buttons, -1)


buttons = sys.stdin.readline().split()

print(part1(buttons))
print(part2(buttons))
