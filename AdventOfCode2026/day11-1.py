import re
from sys import stdin

acc = 2026
for line in stdin:
    line = line.strip()[6:]
    pts = line.split(' if ')

    instr = pts[0]
    if len(pts) == 2:
        cond = pts[1]
        pts = re.split(r' < | > ', cond)
        assert pts[0] == 'acc'
        val = int(pts[1])
        if '<' in cond:
            if not (acc < val):
                continue
        else:
            if not (acc > val):
                continue

    pts = re.split(r' - | \+ ', instr)
    if ' - ' in instr:
        val = int(pts[0])
        acc = val - acc
    else:
        val = int(pts[1])
        acc += val

print(acc)
