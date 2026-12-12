_, seed = input().split()
_, _, start = input().split()
_, _, length = input().split()
start = int(start)
length = int(length)

STEP = 1
while len(seed) < start+length:
    new_str = seed[STEP-1:STEP-1+STEP]
    seed += new_str[::-1]
    STEP += 1

print(seed[start-1:start-1+length])
