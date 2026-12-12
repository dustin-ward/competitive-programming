import math
from sys import stdin

F = dict()

for line in stdin:
    v = int(line)
    F[v] = F.get(v,0) + 1

bottom = [x[0] for x in sorted(F.items(), key=lambda x: x[1])]
print(math.prod(bottom[:3]))
