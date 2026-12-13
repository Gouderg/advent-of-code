
data: list[str] = []
with open("input.txt", "r") as file:
    for row in file:
        row = row.replace('\n', '')
        data.append(row)


def min_period(bar):
    n = len(bar)
    for p in range(1, n + 1):
        ok = True
        for k in range(p):
            known = {c for c in bar[k::p] if c != '?'}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p
    return n
    
# Part 1.
count = 0
for bar in data:
    count += min_period(bar)

print("Part 1:", count)

# Part 2.
count = 0
for bar in data:
    count += min_period(bar)

print("Part 2:", min_period(''.join(data)))