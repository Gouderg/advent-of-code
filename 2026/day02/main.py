instructions = "roygbv"


data = "" 
with open("input.txt", "r") as file:
    for row in file:
        data = row.replace('\n', '')

# Part 1.
def part1():

    count = 0
    l_index, index = 0, 0
    for c in data:
        if index == 0 and c == instructions[index % 6]:
            index += 1

        while instructions[index % 6] != c:
            index += 1

        count += index - l_index
        l_index = index
        index += 1
    return count

print('Part 1:', part1())

# Part 2.
def part2():
    

    from collections import Counter

    memory = []
    d = Counter(data)

    instructions = "roygbvroygbv"
    def next_bigger(l):
        memory.append(l)
        b_c, b_step = '', 0
        t_instruction = instructions[instructions.index(l):]
        for f in d:
            if f in memory: continue
            f_i = t_instruction.index(f)
            if f_i > b_step:
                b_step = f_i
                b_c = f

        return b_c, b_step

    
    c_l = 'r'
    count = d[c_l] * 6
    for i in range(len(d)-1):
        c_l, step = next_bigger(c_l)
        count += step
        count += (d[c_l] - 1) * 6

    return count

print("Part 2:", part2())