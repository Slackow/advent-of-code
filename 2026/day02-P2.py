
vals = {v: i for i, v in enumerate('roygbv')}
vals['r'] = 6
inst = input()

for v, i in vals.items():
    inst = inst.replace(v, str(i))
inst = ''.join(reversed(sorted(inst)))
for v, i in vals.items():
    inst = inst.replace(str(i), v)
print(inst)
pos = 0
for v in inst:
    pos += 6 - (((pos % 6) - vals[v]) % 6)

print(pos)
