import sys

raw = sys.stdin.read().split()
board = [[t == '#' for t in row] for row in raw]
s = len(board)
assert len(board[0]) == s

total = 0

for row1 in range(s):
    for col1 in range(s):
        if not board[row1][col1]:
            continue
        for row2 in range(row1+1, min(s, s - (col1 - row1))):
            if not board[row2][col1]:
                continue
            if not board[row1][col1 + row2 - row1]:
                continue
            total += board[row2][col1 + row2 - row1]

print(total)
