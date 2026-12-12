from sys import stdin

G = {}
for line in stdin:
    a, bb = line.strip().split('-')
    a = int(a)
    bb = [int(x) for x in bb.split(',')]
    for b in bb:
        G.setdefault(a, set()).add(b)
        G.setdefault(b, set()).add(a)
N = len(G)

KNOWN = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026
# KNOWN = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
# TARGET = 7


def get_candidate_coords(target):

    dists = {}
    for id, coord in KNOWN.items():

        Q = [(id, 0)]
        V = set([id])
        while Q:
            u, d = Q.pop(0)

            if u == target:
                dists[id] = d
                break

            for v in G[u]:
                if v not in V:
                    V.add(v)
                    Q.append((v, d + 1))

    def dist(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    radii = {}
    dy = [0, -1, 0, 1]
    dx = [-1, 0, 1, 0]
    for i, d in dists.items():

        Q = [(KNOWN[i], 0)]
        V = set([KNOWN[i]])
        while Q:
            u, du = Q.pop(0)

            if du == d:
                radii.setdefault(i, set()).add(u)
                continue

            for k in range(4):
                v = (u[0] + dx[k], u[1] + dy[k])
                if v not in V:
                    V.add(v)
                    Q.append((v, du + 1))

    ret = radii[1] & radii[2] & radii[3]
    for i in radii:
        if i not in [1, 2, 3]:
            ret = ret & radii[i]
    return ret


candidates = get_candidate_coords(TARGET)
print(len(candidates))
exit(0)
next_node = 4
while len(candidates) != 1:
    print("CANDIDATES:", len(candidates))

    try:
        c = get_candidate_coords(next_node)
        if len(c) == 1:
            [coord] = c
            print("Found", next_node, "at", coord)
            KNOWN[next_node] = coord
    except KeyError:
        pass

    next_node += 1
    candidates = get_candidate_coords(TARGET)

print("ANS:", candidates)
