import sys
sys.setrecursionlimit(100000)
buttons = [s[1:-1] for s in input().split()]
ans = set()


def f(val, depth):
    for b in buttons:
        new_val = 0
        if b == 'bksp':
            if val < 10:
                new_val = 0
            else:
                new_val = val // 10
        elif b == 'oct':
            new_val = int(format(val, 'o'))
        elif '->' in b:
            x, y = b.split('->')
            new_val = int(str(val).replace(x, y))
        elif '*' in b:
            y = int(b[1:])
            new_val = val * y
        elif '/' in b:
            y = int(b[1:])
            new_val = val // y
        else:
            new_val = (val * 10) + int(b)

        if new_val > 9999:
            continue

        if new_val in ans:
            continue

        ans.add(new_val)
        f(new_val, depth + 1)


f(0, 0)

print(sum(ans))
