# https://adventofcode.com/2026/day/4#part2

barcode = ''.join(open(0).read().split())
for i in range(1, 100000):
    j, k, instructions = 0, 0, [''] * i
    while j < len(barcode):
        if barcode[j] != '?':
            if instructions[k] != '' and instructions[k] != barcode[j]: break
            instructions[k] = barcode[j]
        j, k = j + 1, (k + 1) % i
    else:
        print(i)
        quit()
