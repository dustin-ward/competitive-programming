from sys import stdin

rows = [set() for _ in range(200)]
cols = [set() for _ in range(200)]
allpoints = set()
for i, line in enumerate(stdin):
    for j, c in enumerate(line):
        if c == '#':
            allpoints.add((i,j))
            rows[i].add(j)
            cols[j].add(i)

ans = 0
for i in range(len(rows)):
    for j in rows[i]:
        top_left = (i,j)

        for i1 in range(i+1, len(rows)):
            for j1 in rows[i1]:
                if j1 > j:
                    continue

                bottom_left = (i1, j1)

                dx = j1-j
                dy = i1-i
                if (i1-dx, j1+dy) in allpoints and (i-dx, j+dy) in allpoints:
                    ans += 1

print(ans)
