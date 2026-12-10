import sys
from collections import deque


def fill_board(board):
    changed = True
    while changed:
        changed = False

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] != '.':
                    continue

                cu = board[r - 1][c] if r > 0 else None
                cd = board[r + 1][c] if r < len(board) - 1 else None
                cl = board[r][c - 1] if c > 0 else None
                cr = board[r][c + 1] if c < len(board[r]) - 1 else None

                up = cu and ".F7|".find(cu) != -1
                down = cd and ".|LJ".find(cd) != -1
                left = cl and ".-FL".find(cl) != -1
                right = cr and ".-7J".find(cr) != -1

                if [up, down, left, right].count(True) > 2:
                    up = cu and "F7|".find(cu) != -1
                    down = cd and "|LJ".find(cd) != -1
                    left = cl and "-FL".find(cl) != -1
                    right = cr and "-7J".find(cr) != -1

                if [up, down, left, right].count(True) > 2:
                    continue

                if up and left:
                    board[r][c] = 'J'
                elif up and right:
                    board[r][c] = 'L'
                elif down and left:
                    board[r][c] = '7'
                elif down and right:
                    board[r][c] = 'F'
                elif up and down:
                    board[r][c] = '|'
                elif right and left:
                    board[r][c] = '-'
                else:
                    continue

                changed = True

    return board


def calculate_printing_cost(board):
    microseconds = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    total_microseconds = 0

    for r in range(len(board)):
        for c in range(len(board[r])):
            pos_factor = r + 1 + c * 1000
            total_microseconds += microseconds.get(board[r][c], 0) * pos_factor

    return total_microseconds


def get_cycle_info(board):
    q = deque([(0, 1)])

    visited = set()
    dots = 0

    while len(q):
        pos = q.popleft()

        (r, c) = pos

        if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]) or board[r][c] == '#':
            continue

        if pos in visited:
            continue

        visited.add(pos)

        (r, c) = pos
        match board[r][c]:
            case 'F':
                q.append((r + 1, c))
                q.append((r, c + 1))
            case '-':
                q.append((r, c - 1))
                q.append((r, c + 1))
            case '7':
                q.append((r, c - 1))
                q.append((r + 1, c))
            case '|':
                q.append((r - 1, c))
                q.append((r + 1, c))
            case 'J':
                q.append((r - 1, c))
                q.append((r, c - 1))
            case 'L':
                q.append((r - 1, c))
                q.append((r, c + 1))
            case '.':
                q.append((r - 1, c))
                q.append((r + 1, c))
                q.append((r, c - 1))
                q.append((r, c + 1))
                dots += 1

    return (len(visited), dots)


def part1(board):
    board = fill_board(board)

    return calculate_printing_cost(board)


def part2(board):
    expected_cycle_length = len(board) * len(board[0])
    for line in board:
        for c in line:
            if c == '#':
                expected_cycle_length -= 1

    q = deque([board])
    while len(q) > 0:
        b = fill_board(q.pop())

        (cycle_length, dots) = get_cycle_info(b)

        if cycle_length != expected_cycle_length:
            continue

        if dots == 0:
            return calculate_printing_cost(b)

        for r in range(0, len(b)):
            c = 0
            while c < len(b[r]) and b[r][c] != '.':
                c += 1

            if c == len(b[r]):
                continue

            cu = b[r - 1][c] if r > 0 else None
            cd = b[r + 1][c] if r < len(b) - 1 else None
            cl = b[r][c - 1] if c > 0 else None
            cr = b[r][c + 1] if c < len(b[r]) - 1 else None

            up = cu and ".F7|".find(cu) != -1
            down = cd and ".|LJ".find(cd) != -1
            left = cl and ".-FL".find(cl) != -1
            right = cr and ".-7J".find(cr) != -1

            k_up = cu and "F7|".find(cu) != -1
            k_down = cd and "|LJ".find(cd) != -1
            k_left = cl and "-FL".find(cl) != -1
            k_right = cr and "-7J".find(cr) != -1

            if up and left and not k_right and not k_down:
                nb = [line.copy() for line in b]
                nb[r][c] = 'J'
                q.append(nb)

            if up and right and not k_left and not k_down:
                nb = [line.copy() for line in b]
                nb[r][c] = 'L'
                q.append(nb)

            if down and left and not k_up and not k_right:
                nb = [line.copy() for line in b]
                nb[r][c] = '7'
                q.append(nb)

            if down and right and not k_left and not k_up:
                nb = [line.copy() for line in b]
                nb[r][c] = 'F'
                q.append(nb)

            if up and down and not k_left and not k_right:
                nb = [line.copy() for line in b]
                nb[r][c] = '|'
                q.append(nb)

            if right and left and not k_up and not k_down:
                nb = [line.copy() for line in b]
                nb[r][c] = '-'
                q.append(nb)

            break

    return 0


board = [list(line.strip()) for line in sys.stdin.readlines()]

print(part1(board))
print(part2(board))
