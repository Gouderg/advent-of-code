data = []
with open("input.txt", "r") as file:
    for row in file:
        row = row.replace("\n", "")
        data.append(int(row))


# Part 1.
count = {}
for elt in data:
    if elt not in count:
        count[elt] = 0
    count[elt] += 1

count2 = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
count3 = 1
for i, elt in enumerate(count2):
    if i == 3: break
    
    count3 *= elt


print("Part 1:", count3)

# Part 2.
count = {}
for elt in data:
    if elt not in count:
        count[elt] = 0
    count[elt] += 1

count2 = dict(sorted(count.items(), key=lambda item: item[1]))
count3 = 1
for i, elt in enumerate(count2):
    if i == 3: break
    
    count3 *= elt


print("Part 1:", count3)