
vals = {v: i for i, v in enumerate('roygbv')}

pos = 0
for v in input():
    pos += 6 - (((pos % 6) - vals[v]) % 6)

print(pos)
