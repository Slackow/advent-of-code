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

# print(*board, sep='\n')
print(board[s//2][s//2])
