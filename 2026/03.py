# https://adventofcode.com/2026/day/3

forest = [line.rstrip() for line in open(0)]

print(sum([1 for x in range(len(forest) - 1) for y in range(len(forest) - 1) for side in
           range(1, min(len(forest) - x, len(forest) - y)) if '#' ==
           forest[y][x] == forest[y + side][x] == forest[y][x + side] == forest[y + side][x + side]]))

# More efficient and readable:

squares = 0
for x in range(len(forest) - 1):
    for y in range(len(forest) - 1):
        if forest[y][x] == '#':
            squares += sum([1 for s in range(1, min(len(forest) - x, len(forest) - y)) if '#' == forest[y + s][x] == forest[y][x + s] == forest[y + s][x + s]])
print(squares)
