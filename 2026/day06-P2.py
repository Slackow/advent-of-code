import sys

connections = {}
data = sys.stdin.read().split()

for line in data:
    c_from, c_to = line.split('-')
    c_to = c_to.split(',')
    connections.setdefault(c_from, set()).update(c_to)
    for c in c_to:
        connections.setdefault(c, set()).add(c_from)

s = int(len(connections) ** 0.5)
print(s)

board = [[None] * s for _ in range(s)]
placed = set()
for corner, to in connections.items():
    if len(to) == 2:
        board[0][0] = corner
        placed.add(corner)
        for i in range(1, s):
            options = connections[board[0][i-1]] - placed
            for option in options:
                if len(connections[option]) < 4:
                    board[0][i] = option
                    placed.add(option)
                    break
        break
for row in range(1, s):
    for col in range(s):
        for option in (connections[board[row-1][col]] - placed):
            board[row][col] = option
            placed.add(option)

# 1 : 30, 47
# 2 : 59, 29
# 3 : 35, 56
row_order = []
col_order = []
for row in range(s):
    for col in range(s):
        if board[row][col] in ('1','2','3'):
            row_order.append(board[row][col])
        if board[col][row] in ('1','2','3'):
            col_order.append(board[col][row])

if (row_order not in (['1','3','2'], ['2','3','1']) or
    col_order not in (['2','1','3'], ['3','1','2'])):
    # needs diagonal flip
    for row in range(s):
        for col in range(row+1, s):
            board[row][col], board[col][row] = board[col][row], board[row][col]

row_order = []
col_order = []
for row in range(s):
    for col in range(s):
        if board[row][col] in ('1','2','3'):
            row_order.append(board[row][col])
        if board[col][row] in ('1','2','3'):
            col_order.append(board[col][row])

if row_order != ['1', '3', '2']:
    board = board[::-1]
if col_order != ['2', '1', '3']:
    board = [row[::-1] for row in board]

x2026 = None
y2026 = None
for row in range(s):
    for col in range(s):
        if board[row][col] == '1':
            x1, y1 = col, row
        elif board[row][col] == '2026':
            x2026, y2026 = col, row
x2026 -= x1 - 47
y2026 -= y1 - 30

print(f'{x2026},{y2026}')
