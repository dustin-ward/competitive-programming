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
        for i2 in cols[j]:
            if i2 <= i:
                continue

            bottom_left = (i2, j)

            s = i2-i
            j2 = j+s

            if (i2, j2) in allpoints and (i,j2) in allpoints:
                ans += 1

print(ans)
