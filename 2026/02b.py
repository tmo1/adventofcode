# https://adventofcode.com/2026/day/2#part2

from collections import defaultdict

waypoints = 'roygbv'
program = 'r' + open(0).readline().strip()
steps = {}
for i, waypoint1 in enumerate(waypoints):
    for j, waypoint2 in enumerate(waypoints[i + 1:], start=i + 1):
        steps[(waypoint1, waypoint2)], steps[(waypoint2, waypoint1)] = j - i, i - j + 6
waypoint_breakdown = defaultdict(int)
for waypoint in program: waypoint_breakdown[waypoint] += 1
sequence, remaining = ['r'], {k for k in waypoint_breakdown.keys() if k != 'r'}
while remaining:
    n = max(remaining, key=lambda x: steps[(sequence[-1], x)])
    remaining.remove(n)
    sequence.append(n)
total = 0
for i, waypoint in enumerate(sequence):
    total += (waypoint_breakdown[waypoint] - 1) * 6
    if i < len(sequence) - 1: total += steps[(waypoint, sequence[i + 1])]
print(total)
