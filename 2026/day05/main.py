from itertools import product
import sys
sys.setrecursionlimit(10000)

instructions = []
with open("input.txt") as file:
    for row in file:
        instructions = row.replace('\n', '').split(' ')


def compute(ins):

    cpt = 0

    for a in ins:

        if "bksp" in a:
            if cpt < 10:
                cpt = 0
            else:
                cpt = int(str(cpt)[:len(str(cpt))-1])

        elif "oct" in a:
            cpt = int(format(int(cpt), 'o'))

        elif "->" in a:
            cpt = int(str(cpt).replace(a[1], a[4]))

        elif "*" in a:
            cpt *= int(a[2]) 

        elif "/" in a:
            cpt = cpt // int(a[2]) 

        else:
            if cpt == 0:
                cpt = int(a[1])
            else:
                cpt = int(str(cpt) + a[1])
    return cpt


count = {0: 1}
for elt in product(instructions, repeat=1):
    c = compute(elt)

    if c not in count:
        count[c] = 0
    count[c] += 1

for elt in product(instructions, repeat=2):

    c = compute(elt)
    if c not in count:
        count[c] = 0
    count[c] += 1

for elt in product(instructions, repeat=3):

    c = compute(elt)
    
    if c not in count:
        count[c] = 0
    count[c] += 1

print("Part 1:", sum([d for d in count]))


def compute(cpt, a):

    if "bksp" in a:
        if cpt < 10:
            cpt = 0
        else:
            cpt = int(str(cpt)[:len(str(cpt))-1])

    elif "oct" in a:
        tmp_cpt = int(format(int(cpt), 'o'))
        if tmp_cpt <= 9999:
            cpt = tmp_cpt

    elif "->" in a:
        cpt = int(str(cpt).replace(a[1], a[4]))

    elif "*" in a:
        tmp_cpt = cpt * int(a[2])
        if tmp_cpt <= 9999:
            cpt = tmp_cpt

    elif "/" in a:
        cpt = cpt // int(a[2]) 

    else:
        if cpt == 0:
            cpt = int(a[1])
        else:
            tmp_cpt = int(str(cpt) + a[1])
            if tmp_cpt <= 9999:
                cpt = tmp_cpt
            
    
    return cpt


def explore(values, current_val, depth):

    for ins in instructions:
        tmp_val = compute(current_val, ins)
        if values[tmp_val] != 0: continue
        values[tmp_val] = 1

        explore(values, tmp_val, depth+1)

    return values

# Part 2.
values = {k: 0 for k in range(10000)}

values = explore(values, 0, 0)
cpt = 0
for v in values:
    if values[v] == 0: continue
    cpt += v

print("Part 2:", cpt)