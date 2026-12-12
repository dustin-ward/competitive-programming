import math
from fractions import Fraction
_, seed = input().split()
_, _, start = input().split()
_, _, length = input().split()
start = int(start) + 100000000000000
length = int(length)
SEED_LEN = len(seed)

# T = (n * (n+1)) / 2
# n = (sqrt(8T+1) - 1) / 2
def t_num(T):
    return (math.isqrt((8*T) + 1) - 1) // 2

def n_num(N):
    return (N*(N-1))//2

def prev_char_pos(char_pos):
    t = t_num(char_pos-SEED_LEN)
    k = char_pos - (n_num(t+1) + SEED_LEN)

    return t + t - k

ans = ""
for i in range(length):
    char_pos = start-1 + i
    while char_pos >= SEED_LEN:
        char_pos = prev_char_pos(char_pos)
    ans += seed[char_pos]

print(ans)
