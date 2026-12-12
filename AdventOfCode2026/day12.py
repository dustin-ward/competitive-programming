import heapq
from sys import stdin

ROOMS = {}
N = 0
DX = [-1, 0, 1, 0]
DY = [0, -1, 0, 1]
ENTRANCES = []
LEVELS = 10


def bounds(i, j, d):
    return i >= 0 and i < N and j >= 0 and j < N and d >= 0 and d < 4


def idx(i, j, d):
    return (i * N * 4) + (j * 4) + d


def ijd(idx):
    return idx // (N * 4), (idx // 4) % N, idx % 4


def sssp(graph, source):
    dists = [-1] * len(graph)
    PQ = [(0, source)]
    dists[source] = 0
    while PQ:
        d, u = heapq.heappop(PQ)

        if dists[u] != -1 and dists[u] < d:
            continue

        for (v, w) in graph[u]:
            if dists[v] == -1 or d + w < dists[v]:
                dists[v] = d + w
                heapq.heappush(PQ, (d + w, v))

    return dists


class Room:
    def __init__(cls, recursive, mundane):
        cls.recursive = recursive.copy()
        cls.mundane = mundane.copy()
        cls.dists = {level: [[-1 if i != j else 0 for j in range(4)] for i in range(4)] for level in range(LEVELS)}


# READ INPUT
inpt = "".join(stdin)
for pts in inpt.split("\n\n\n"):
    pts2 = pts.split("\n\n")
    room = pts2[0][6:-2]
    recursive = [list(line) for line in pts2[1].split('\n')]
    mundane = [list(line) for line in pts2[2].strip().split('\n')]

    N = len(mundane)

    ROOMS[room] = Room(recursive, mundane)

ENTRANCES = [(N // 2, 0), (0, N // 2), (N // 2, N - 1), (N - 1, N // 2)]

for level in range(LEVELS):
    for r, room in ROOMS.items():

        # Build graph
        graph = [[] for _ in range(N * N * 4)]
        for i in range(N):
            for j in range(N):
                for d in range(4):
                    u = idx(i, j, d)

                    # Connect to neighbour cell
                    dd = (d + 2) % 4
                    ii, jj = i + DY[d], j + DX[d]
                    if bounds(ii, jj, dd) and (level != 0 or room.mundane[ii][jj] != '#'):
                        v = idx(ii, jj, dd)
                        graph[u].append((v, 1))

                    # Connect within cell
                    for dd in range(4):
                        if dd == d:
                            continue
                        v = idx(i, j, dd)
                        if level > 0:
                            room2 = room.recursive[i][j]
                            dist = ROOMS[room2].dists[level - 1][d][dd]
                            if dist != -1:
                                graph[u].append((v, dist))
                        else:
                            graph[u].append((v, 0))

        # SSSP
        for d, (i, j) in enumerate(ENTRANCES):
            u = idx(i, j, d)
            dists = sssp(graph, u)
            for d2, (i2, j2) in enumerate(ENTRANCES):
                v = idx(i2, j2, d2)
                room.dists[level][d][d2] = dists[v]

print(ROOMS['T'].dists[LEVELS - 1][0][2])
