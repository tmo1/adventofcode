# https://adventofcode.com/2026/day/2

waypoints = 'roygbv'
program = 'r' + open(0).readline().strip()
steps = {(waypoint, waypoint): 6 for waypoint in waypoints}
for i, waypoint1 in enumerate(waypoints):
    for j, waypoint2 in enumerate(waypoints[i + 1:], start=i + 1):
        steps[(waypoint1, waypoint2)], steps[(waypoint2, waypoint1)] = j - i, i - j + 6
print(sum([steps[(waypoint, program[i + 1])] for i, waypoint in enumerate(program[:-1])]))
