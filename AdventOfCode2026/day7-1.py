from sys import stdin

LOCATIONS = {}

for line in stdin:
    pts = line.strip().split()
    l = pts[0]
    if pts[2] == 'at':
        x, y = [int(x) for x in pts[3].split(',')]
        LOCATIONS[l] = ('AT', (x, y))
    elif pts[2] == 'between':
        a, b = pts[3], pts[5]
        LOCATIONS[l] = ('BETWEEN', (a, b))
    else:
        x, y = [int(x) for x in pts[2].split(',')]
        b = pts[4]
        LOCATIONS[l] = ('FROM', (x, y), b)


def find(name):
    assert name in LOCATIONS

    if LOCATIONS[name][0] == 'AT':
        return LOCATIONS[name][1]
    elif LOCATIONS[name][0] == 'BETWEEN':
        a, b = LOCATIONS[name][1]
        a_pos = find(a)
        b_pos = find(b)
        min_x = min(a_pos[0], b_pos[0])
        min_y = min(a_pos[1], b_pos[1])
        max_x = max(a_pos[0], b_pos[0])
        max_y = max(a_pos[1], b_pos[1])
        dx = max_x - min_x
        dy = max_y - min_y
        return (min_x + (dx//2), min_y + (dy//2))
    elif LOCATIONS[name][0] == 'FROM':
        dx, dy = LOCATIONS[name][1]
        b_pos = find(LOCATIONS[name][2])
        return (b_pos[0]+dx, b_pos[1]+dy)


print(find('SHOVEL'))
