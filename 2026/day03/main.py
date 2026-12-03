data = []

with open("input.txt", "r") as file:
    for row in file:
        row = list(row.replace("\n", ""))
        data.append(row)

# Part 1.
count = 0
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == '.' or len(data) - 1 == i: continue

        # Check right.
        for k in range(j+1, len(data)):
            if data[i][k] == '.': continue
            diff = k - j

            if i + diff >= len(data): continue
            
            # Check bottom.
            if data[i+diff][k] == '.': continue

            # Check left.
            if data[i+diff][j] == '.': continue

            count += 1

print("Part 1:", count)

# Part 2.
count = 0
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == '.' or len(data) - 1 == i: continue

        # Check right.
        for k in range(j+1, len(data[i])):
            for l in range(i, len(data)):

                if data[l][k] == '.': continue
                diff = k - j
                diff2 = l - i

                n_i, n_j = l + diff, k - diff2
                if n_i >= len(data) or n_j < 0: continue
                
                # Check bottom.
                if data[n_i][n_j] == '.': continue

                nn_i, nn_j = n_i - diff2, n_j - diff
                if nn_i < 0 or nn_j < 0: continue

                # Check left.
                if data[nn_i][nn_j] == '.': continue
                count += 1

print("Part 2:", count)