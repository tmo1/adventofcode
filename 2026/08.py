# https://adventofcode.com/2026/day/8

input_ = open(0).read().split()
seed, pw_start, pw_length, n = input_[1], int(input_[4]) - 1, int(input_[7]), 0
while len(seed) < pw_start + pw_length:
    seed, n = seed + seed[n:n + n + 1][::-1], n + 1
print(seed[pw_start:pw_start + pw_length])
