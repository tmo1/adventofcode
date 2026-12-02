# https://adventofcode.com/2026/day/1

from collections import defaultdict

ids = defaultdict(int)
for n in open(0): ids[int(n)] += 1
ids_sorted = list(sorted(ids.items(), key=lambda x: x[1], reverse=True))
print(ids_sorted[0][0] * ids_sorted[1][0] * ids_sorted[2][0])
