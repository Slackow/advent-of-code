import sys

buttons = sys.stdin.read().split()

def press(v: int, button: str) -> int:
    def plain():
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
    a = plain()
    return a if a <= 9999 else 0

numbers = {0}
oldsize = len(numbers)
while True:
    new_numbers = set()
    for b in buttons:
        for n in numbers:
            new_numbers.add(press(n, b))
    numbers |= new_numbers
    if oldsize == len(numbers):
        break
    oldsize = len(numbers)

print(sum(numbers))
