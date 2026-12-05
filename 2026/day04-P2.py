import sys

lines = [sys.stdin.read().replace('\n', '')]

def min_inst(line: str) -> int:
    for size in range(1, len(line) + 1):
        slot = [None] * size
        for i, c in enumerate(line):
            if c == '?':
                continue
            if slot[i % size] is None:
                slot[i % size] = c
            elif slot[i % size] != c:
                break
        else: # nobreak
            return size

print(sum(min_inst(line) for line in lines))
