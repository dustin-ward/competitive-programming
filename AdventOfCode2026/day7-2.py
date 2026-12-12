from sys import stdin
import numpy as np

RULES = []
NAMES = {}

for line in stdin:
    pts = line.strip().split()
    ll = pts[0]
    if pts[2] == 'at':
        x, y = [int(x) for x in pts[3].split(',')]
        RULES.append(('AT', ll, (x, y)))
        NAMES[ll] = NAMES.get(ll, len(NAMES))
    elif pts[2] == 'between':
        a, b = pts[3], pts[5]
        RULES.append(('BETWEEN', ll, (a, b)))
        NAMES[ll] = NAMES.get(ll, len(NAMES))
        NAMES[a] = NAMES.get(a, len(NAMES))
        NAMES[b] = NAMES.get(b, len(NAMES))
    else:
        x, y = [int(x) for x in pts[2].split(',')]
        b = pts[4]
        RULES.append(('FROM', ll, ((x, y), b)))
        NAMES[ll] = NAMES.get(ll, len(NAMES))
        NAMES[a] = NAMES.get(a, len(NAMES))
        NAMES[b] = NAMES.get(b, len(NAMES))

A = []
B = []

for r in RULES:
    rowA = [0] * len(NAMES)
    rowB = []
    name = r[1]
    id = NAMES[name]
    if r[0] == 'AT':
        rowA[id] = 1
        rowB = list(r[2])
    elif r[0] == 'FROM':
        id2 = NAMES[r[2][1]]
        rowA[id] = 1
        rowA[id2] = -1
        rowB = list(r[2][0])
    else:  # r[0] == 'BETWEEN'
        id2 = NAMES[r[2][0]]
        id3 = NAMES[r[2][1]]
        rowA[id] = 2
        rowA[id2] = -1
        rowA[id3] = -1
        rowB = [0, 0]

    A.append(rowA)
    B.append(rowB)


A = np.array(A)
print(A.shape)
B = np.array(B)
print(B.shape)
C = np.linalg.lstsq(A, B)
print(C[0][NAMES['X']])
