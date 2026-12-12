from sys import stdin
PCB = [list(line.strip()) for line in stdin]
N = len(PCB)
M = len(PCB[0])

DX = [-1, 0, 1, 0]
DY = [0, -1, 0, 1]
DP = [set(['F', 'L', '-']), set(['F', '7', '|']), set(['7', 'J', '-']), set(['L', 'J', '|'])]
CONNECTIONS = {
    frozenset([1, 3]): '|',
    frozenset([0, 2]): '-',
    frozenset([2, 3]): 'F',
    frozenset([0, 3]): '7',
    frozenset([1, 2]): 'L',
    frozenset([0, 1]): 'J',
}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}


def bounds(i, j):
    return i >= 0 and i < N and j >= 0 and j < M


changed = True
while changed:
    changed = False

    for i in range(N):
        for j in range(M):
            c = PCB[i][j]
            if c != '.':
                continue

            connected = set()
            blocked = set()
            for k in range(4):
                ii, jj = i + DY[k], j + DX[k]
                if not bounds(ii, jj):
                    blocked.add(k)
                    continue

                cc = PCB[ii][jj]
                if cc in DP[k]:
                    connected.add(k)
                elif cc != '.':
                    blocked.add(k)

            if len(blocked) == 2:
                connected = set([0, 1, 2, 3]).difference(blocked)

            if len(connected) == 2:
                connected = frozenset(connected)
                assert connected in CONNECTIONS
                PCB[i][j] = CONNECTIONS[connected]
                changed = True


def print_cost(pcb):
    sum = 0
    for i in range(N):
        for j in range(M):
            factor = 1 + i + (j * 1000)
            sum += factor * COST[PCB[i][j]]
    return sum


print(print_cost(PCB))
