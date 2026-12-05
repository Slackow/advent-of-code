import sys

buttons = sys.stdin.read().split()

def press(v: int, button: str) -> int:
    match list(button[1:3]):
        case ['o', 'c']:
            return int(oct(v)[2:])
        case ['b', 'k']:
            return v // 10
        case ['/', n]:
            return v // int(n)
        case ['*', n]:
            return v * int(n)
        case [_, '-']:
            return int(str(v).replace(button[1], button[4]))
        case [n, _]:
            return v * 10 + int(n)

numbers = {0}

for b1 in buttons:
    p1 = press(0, b1)
    numbers.add(p1)
    for b2 in buttons:
        p2 = press(p1, b2)
        numbers.add(p2)
        for b3 in buttons:
            p3 = press(p2, b3)
            numbers.add(p3)

print(sum(numbers))
