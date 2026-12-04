# https://adventofcode.com/2026/day/4

cost = 0
for line in open(0):
    for i in range(1, 10):
        j, k, instructions = 0, 0, [''] * i
        while j < len(line) - 1:
            if line[j] != '?':
                if instructions[k] != '' and instructions[k] != line[j]: break
                instructions[k] = line[j]
            j, k = j + 1, (k + 1) % i
        else:
            cost += i
            break
print(cost)
