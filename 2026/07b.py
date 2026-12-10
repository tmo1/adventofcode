# https://adventofcode.com/2026/day/7#part2

from sympy import Symbol, Integer, parse_expr, solve

locations, equations_x, equations_y = {}, [], []
for line in open(0).read().splitlines():
    line = line.split()
    if len(line) == 4:
        locations[line[0]] = line[3].split(',')
    elif len(line) == 5:
        x, y = line[2].split(',')
        equations_x.append(f'{line[4]} {x} - {line[0]}')
        equations_y.append(f'{line[4]} {y} - {line[0]}')
    else:
        equations_x.append(f'{line[5]} + {line[3]} - ({line[0]} * 2)')
        equations_y.append(f'{line[5]} + {line[3]} - ({line[0]} * 2)')
for i in range(len(equations_x)):
    equations_x[i] = parse_expr(equations_x[i], global_dict={'Symbol': Symbol, 'Integer': Integer})
    equations_y[i] = parse_expr(equations_y[i], global_dict={'Symbol': Symbol, 'Integer': Integer})
    for k, v in locations.items():
        equations_x[i] = equations_x[i].subs(k, v[0])
        equations_y[i] = equations_y[i].subs(k, v[1])
print(f'{solve(equations_x)[Symbol('X')]},{solve(equations_y)[Symbol('X')]}')
