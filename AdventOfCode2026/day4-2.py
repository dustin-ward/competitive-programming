from sys import stdin

ans = 1
barcode = ""
for line in stdin:
    barcode += line.strip()

while ans < len(barcode):
    required = {}

    for i, c in enumerate(barcode):
        if c != '?':
            pos = i % ans
            if pos not in required:
                required[pos] = c
            if required[pos] != c:
                break
    else:
        break

    ans += 1

print(ans)
