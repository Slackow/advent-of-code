import sys
from functools import reduce

ints = [int(i) for i in sys.stdin.read().split()]

counter = {}

for i in ints:
    counter.setdefault(i, [0])[0] += 1

out = list(t[::-1] for t in counter.items())

out.sort()

print(out[-3:])

print(reduce(int.__mul__, (x[1] for x in out[-3:])))
