prgm = sorted(input(), key=lambda c: "rvbgyo".find(c))
pos = 0
ans = 0
for c in prgm:
    next = "roygbvroygbv".find(c, pos+1)
    ans += next-pos
    pos = next % 6
print(ans)
