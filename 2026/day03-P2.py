import sys

raw = sys.stdin.read().split()
board = [[t == '#' for t in row] for row in raw]
s = len(board)
assert len(board[0]) == s

points = []

for row1 in range(s):
    for col1 in range(s):
        if not board[row1][col1]:
            continue
        points.append((row1, col1))

total = 0
point_set = set(points)
for i1, (y1, x1) in enumerate(points):
    for i2, (y2, x2) in enumerate(points[i1+1:]):
        if x1 >= x2:
            continue
        p3 = (y1 + (x2 - x1), x1 - (y2 - y1))
        p4 = (y2 + (x2 - x1), x2 - (y2 - y1))
        total += p3 in point_set and p4 in point_set
# 0 0, 0 1, 1 0
"""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

2, 0
4, 1
1, 2
3, 3

"""
print(total)
