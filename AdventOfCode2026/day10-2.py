import heapq
from sys import stdin
N = 0
M = 0
DX = [-1, 0, 1, 0]
DY = [0, -1, 0, 1]


def bounds(i, j):
    return i >= 0 and i < N and j >= 0 and j < M


def idx(i, j):
    return (i * M) + j


def ij(idx):
    return idx // M, idx % M


def sssp(graph, source):
    dist = [int(1E9) for _ in range(N * M)]
    path = [int(1E9) for _ in range(N * M)]
    dist[source] = 0

    PQ = [(0, source)]
    while PQ:
        d, u = heapq.heappop(PQ)

        if dist[u] < d:
            continue

        for v in graph[u]:
            d2 = d + 1
            if d2 < dist[v]:
                dist[v] = d2
                path[v] = u
                heapq.heappush(PQ, (d2, v))

    return dist, path


def a_star(map, source, target, dist_shelter):
    dist = {source: 0}
    PQ = [(0, 0, source)]
    while PQ:
        f, d, u = heapq.heappop(PQ)

        if set(u) == target:
            return d

        if dist[u] < d:
            continue

        for k in range(4):
            v = ()
            for x in u:
                i, j = ij(x)
                ii, jj = i + DY[k], j + DX[k]
                if bounds(ii, jj) and map[ii][jj] != '#':
                    v += (idx(ii, jj),)
                else:
                    v += (x,)

            d2 = d + 1
            if v not in dist or d2 < dist[v]:
                dist[v] = d2
                h = max(dist_shelter[x] for x in v)
                heapq.heappush(PQ, (d2 + h, d2, v))

    return None


def solve(map):
    global N
    N = len(map)
    global M
    M = len(map[0])

    robots = tuple(idx(i, j) for i, row in enumerate(map) for j, col in enumerate(row) if map[i][j] == '@')
    shelters = set(idx(i, j) for i, row in enumerate(map) for j, col in enumerate(row) if map[i][j] == 'S')

    G = [[] for _ in range(N * M)]
    for i in range(N):
        for j in range(M):
            c = map[i][j]
            if c == '#':
                continue

            for k in range(4):
                ii, jj = i + DY[k], j + DX[k]
                if bounds(ii, jj) and map[ii][jj] != '#':
                    G[idx(i, j)].append(idx(ii, jj))

    dist_shelter = [-1] * (N * M)
    for s in shelters:
        dist, _ = sssp(G, s)
        for i, d in enumerate(dist):
            if d != int(1E9):
                dist_shelter[i] = d

    start = robots
    ans = a_star(map, start, shelters, dist_shelter)
    return ans


ans = 1
P = []
for line in stdin:
    line = line.strip()
    if line == "":
        ans *= solve(P)
        P = []
    else:
        P.append(line)
ans *= solve(P)
print(ans)
