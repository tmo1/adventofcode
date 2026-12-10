# https://adventofcode.com/2026/day/8#part2

input_ = open(0).read().split()
seed, pw_start, pw_length = input_[1], int(input_[4]) - 1 + 100000000000000, int(input_[7])
for i in range(pw_length):
    j = pw_start + i
    while j >= len(seed):
        n = ((-1 + (1 + (8 * (j + 1 - len(seed)))) ** .5) / 2).__ceil__()
        j = len(seed) - 2 - j + n + ((n + 1) * n) // 2
    print(seed[j], end='')
print()

# Alternate form:

# input_ = open(0).read().split()
# seed, pw_start, pw_length = input_[1], int(input_[4]) - 1 + 100000000000000, int(input_[7])
#
# def get_pw_char(i):
#     j = pw_start + i
#     while j >= len(seed):
#         n = ((-1 + (1 + (8 * (j + 1 - len(seed)))) ** .5) / 2).__ceil__()
#         j = len(seed) - 2 - j + n + ((n + 1) * n) // 2
#     return seed[j]
#
# print([get_pw_char(i) for i in range(pw_length)])
