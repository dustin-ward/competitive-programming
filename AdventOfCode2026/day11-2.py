import re
from sys import stdin
import portion as P


class IntInterval(P.AbstractDiscreteInterval):
    _step = 1


instructions = [line.strip()[6:] for line in stdin]

acc_set = IntInterval.from_atomic(P.CLOSED, 2026, 2026, P.CLOSED)
for instruction in instructions[::-1]:

    pts = instruction.split(' if ')
    next_acc = P.empty()
    acc_cpy = acc_set

    accs = []
    for acc in acc_cpy:
        instr = pts[0]

        pts3 = re.split(r' - | \+ ', instr)
        if ' - ' in instr:
            val = int(pts3[0])
            accs.append(IntInterval.from_atomic(P.CLOSED, val - acc.upper, val - acc.lower, P.CLOSED))
        else:
            val = int(pts3[1])
            accs.append(IntInterval.from_atomic(P.CLOSED, acc.lower - val, acc.upper - val, P.CLOSED))
    acc2 = IntInterval(*accs)

    if len(pts) == 2:
        cond = pts[1]
        pts2 = re.split(r' < | > ', cond)
        assert pts2[0] == 'acc'
        val = int(pts2[1])
        if '<' in cond:
            acc_set = acc_set & IntInterval.from_atomic(P.CLOSED, val, P.inf, P.CLOSED)
            acc2 = acc2 & IntInterval.from_atomic(P.CLOSED, -P.inf, val - 1, P.CLOSED)
        else:
            acc_set = acc_set & IntInterval.from_atomic(P.CLOSED, -P.inf, val, P.CLOSED)
            acc2 = acc2 & IntInterval.from_atomic(P.CLOSED, val + 1, P.inf, P.CLOSED)
    else:
        acc_set = IntInterval.from_atomic(P.CLOSED, P.inf, -P.inf, P.CLOSED)

    next_acc = next_acc | acc2
    acc_set = acc_set | next_acc

print(sum((i.upper - i.lower) + 1 for i in acc_set))
