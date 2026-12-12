N = 0
M = 0
def bounds(i, j):
    return i>=0 and i<N and j>=0 and j<M

def ij_to_idx(i, j):
    return (i*M)+j

import heapq
def sssp(graph, source):
    dist = [int(1E9) for _ in range(N*M)]
    path = [int(1E9) for _ in range(N*M)]
    dist[source] = 0

    PQ = [(0, source)]
    while PQ:
        d, u = heapq.heappop(PQ)

        if dist[u] < d:
            continue

        for v in graph[u]:
            if d+1 < dist[v]:
                dist[v] = d+1
                path[v] = u
                heapq.heappush(PQ, (d+1, v))

    return dist, path

from itertools import permutations
def solve(map):
    robots = [(i, j) for i, row in enumerate(map) for j, col in enumerate(row) if map[i][j] == '@']
    shelters = [(i, j) for i, row in enumerate(map) for j, col in enumerate(row) if map[i][j] == 'S']

    DX = [-1, 0, 1, 0]
    DY = [0, -1, 0, 1]
    global N
    N = len(map)
    global M
    M = len(map[0])
    G = [[] for _ in range(N*M)]
    for i in range(N):
        for j in range(M):
            c = map[i][j]
            if c == '#':
                continue

            for k in range(4):
                ii, jj = i+DY[k], j+DX[k]
                if bounds(ii,jj) and map[ii][jj] != '#':
                    G[ij_to_idx(i,j)].append(ij_to_idx(ii,jj))

    dists = []
    for i, (ri,rj) in enumerate(robots):
        for j, (si,sj) in enumerate(shelters):
            d, p = sssp(G, ij_to_idx(ri,rj))
            dists.append((d[ij_to_idx(si,sj)], i, j))

    ans = 0
    selected = {}
    for (d, i, j) in dists:
        if i not in selected and j not in selected.values():
            selected[i] = j
            ans += d
    assert len(selected) == len(robots)

    return ans


from sys import stdin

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
