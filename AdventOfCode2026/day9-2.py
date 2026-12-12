from sys import stdin
PCB = [list(line.strip()) for line in stdin]
N = len(PCB)
M = len(PCB[0])
potential = [[set() for _ in range(M)] for _ in range(N)]

DX = [-1, 0, 1, 0]
DY = [0, -1, 0, 1]
DP = [set(['F', 'L', '-']), set(['F', '7', '|']), set(['7', 'J', '-']), set(['L', 'J', '|'])]
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
MOVE = {'|': [1, 3], '-': [0, 2], 'F': [2, 3], '7': [0, 3], 'L': [1, 2], 'J': [0, 1]}


class UnionFind:

    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def merge(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False

        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra

        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def bounds(i, j):
    return i >= 0 and i < N and j >= 0 and j < M


for i in range(N):
    for j in range(M):
        c = PCB[i][j]
        if c == '.':
            potential[i][j] = set(['-', '|', 'F', 'J', 'L', '7'])
        elif c != '#':
            potential[i][j] = set([c])

uf = UnionFind(N * M)
changed = True
remaining = len([c for row in PCB for c in row if c == '.'])
while changed:
    changed = False

    for i in range(N):
        for j in range(M):
            c = PCB[i][j]
            if c != '.':
                continue

            # Resolve tile
            if len(potential[i][j]) == 1:
                (c,) = potential[i][j]
                PCB[i][j] = c
                potential[i][j] = set()
                changed = True
                remaining -= 1

                to_connect = [(i + DY[k], j + DX[k]) for k in MOVE[c]]
                to_connect = [(ii * M) + jj for (ii, jj) in to_connect]
                assert uf.find(to_connect[0]) != uf.find(to_connect[1])
                uf.merge((i * M) + j, to_connect[0])
                uf.merge((i * M) + j, to_connect[1])

                continue

            # Remove invalid edges
            pre_potential = potential[i][j].copy()
            for k in range(4):
                ii, jj = i + DY[k], j + DX[k]
                if not bounds(ii, jj):
                    potential[i][j] = potential[i][j] - DP[(k + 2) % 4]
                    continue

                if not potential[ii][jj]:
                    cc = PCB[ii][jj]
                    if cc in DP[k]:
                        potential[i][j] = potential[i][j] & DP[(k + 2) % 4]
                    else:
                        potential[i][j] = potential[i][j] - DP[(k + 2) % 4]
                elif not (potential[ii][jj] & DP[k]):
                    potential[i][j] = potential[i][j] - DP[(k + 2) % 4]
            if potential[i][j] != pre_potential:
                changed = True

            # Check for choices that would close a loop
            pre_potential = potential[i][j].copy()
            for c in pre_potential:
                to_connect = [(i + DY[k], j + DX[k]) for k in MOVE[c]]
                to_connect = [(ii * N) + jj for (ii, jj) in to_connect]
                if uf.find(to_connect[0]) == uf.find(to_connect[1]):
                    potential[i][j].remove(c)
            if potential[i][j] != pre_potential:
                changed = True


def print_cost(pcb):
    sum = 0
    for i in range(N):
        for j in range(M):
            factor = 1 + i + (j * 1000)
            sum += factor * COST[PCB[i][j]]
    return sum


print(print_cost(PCB))
