# https://adventofcode.com/2026/day/7

locations, rules = {}, []

for line in open(0).read().splitlines():
    line = line.split()
    if line[2] == 'at':
        x, y = line[3].split(',')
        locations[line[0]] = (int(x), int(y))
    else:
        rules.append(line)
while 'SHOVEL' not in locations:
    for rule in rules:
        if len(rule) == 5:
            if rule[4] in locations:
                x, y = locations[rule[4]]
                x_delta, y_delta = rule[2].split(',')
                locations[rule[0]] = (x + int(x_delta), y + int(y_delta))
            elif rule[0] in locations:
                x, y = locations[rule[0]]
                x_delta, y_delta = rule[2].split(',')
                locations[rule[4]] = (x - int(x_delta), y - int(y_delta))
        else:
            if rule[3] in locations and rule[5] in locations:
                x1, y1 = locations[rule[3]]
                x2, y2 = locations[rule[5]]
                locations[rule[0]] = ((x1 + x2) // 2, (y1 + y2) // 2)
            elif rule[0] in locations and rule[5] in locations:
                x1, y1 = locations[rule[0]]
                x2, y2 = locations[rule[5]]
                locations[rule[3]] = (x1 * 2 - x2, y1 * 2 - y2)
            elif rule[0] in locations and rule[3] in locations:
                x1, y1 = locations[rule[0]]
                x2, y2 = locations[rule[3]]
                locations[rule[5]] = (x2 * 2 - x1, y2 * 2 - y1)
print(locations['SHOVEL'])
