from sys import stdin

G = {}
for line in stdin:
    a, bb = line.strip().split('-')
    bb = bb.split(',')
    for b in bb:
        G.setdefault(a, set()).add(b)
        G.setdefault(b, set()).add(a)


dists = dict()

corners = [x for x in G if len(G[x]) == 2]
for c in corners:
    Q = [(c, 0)]
    V = set(c)
    while Q:
        u, d = Q.pop(0)
        dists.setdefault(u, list()).append(d)

        for v in G[u]:
            if v not in V:
                V.add(v)
                Q.append((v, d + 1))

ans = [x for x in dists if len(set(dists[x])) == 1]
print(ans)
