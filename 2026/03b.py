# https://adventofcode.com/2026/day/3#part2

forest = [line.rstrip() for line in open(0)]
squares = 0
for x in range(len(forest)):
    for y in range(len(forest)):
        if forest[y][x] == '#':
            for y_delta in range(len(forest) - y):
                for x_delta in range(-x, len(forest) - x):
                    if not (0 == x_delta == y_delta or (y_delta == 0 and x_delta < 0)):
                        vertice2 = (x + x_delta, y + y_delta)
                        if 0 <= vertice2[0] < len(forest) and 0 <= vertice2[1] < len(forest) and forest[vertice2[1]][vertice2[0]] == '#':
                            vertice3 = (vertice2[0] - y_delta, vertice2[1] + x_delta)
                            if 0 <= vertice3[0] < len(forest) and 0 <= vertice3[1] < len(forest) and forest[vertice3[1]][vertice3[0]] == '#':
                                vertice4 = (vertice3[0] - x_delta, vertice3[1] - y_delta)
                                if (0 <= vertice4[0] < len(forest) and 0 <= vertice4[1] < len(forest)) and forest[vertice4[1]][vertice4[0]] == '#': squares += 1
print(squares // 2)
