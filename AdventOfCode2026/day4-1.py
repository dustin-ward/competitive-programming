from sys import stdin


barcode_combinations = []


def f(s, pos):
    while pos < len(s) and s[pos] != '?':
        pos += 1

    if pos == len(s):
        barcode_combinations.append(s)
    else:
        for c in 'roygbv':
            new_s = s[:pos] + c + s[pos + 1:]
            f(new_s, pos)


ans = 0
for line in stdin:
    line = line.strip()

    barcode_combinations = []
    f(line, 0)

    min_str_len = 123

    for barcode in barcode_combinations:
        for substr_len in range(1, len(barcode) + 1):
            if substr_len >= min_str_len:
                break

            new_barcode = barcode[:substr_len] * ((len(barcode) // substr_len) + 1)
            if barcode in new_barcode:
                min_str_len = substr_len
                break

    ans += min_str_len

print(ans)
