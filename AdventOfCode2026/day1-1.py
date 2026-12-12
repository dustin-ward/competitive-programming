import math
from sys import stdin

F = dict()

for line in stdin:
    v = int(line)
    F[v] = F.get(v,0) + 1

top = [x[0] for x in sorted(F.items(), reverse=True, key=lambda x: x[1])]
print(math.prod(top[:3]))
