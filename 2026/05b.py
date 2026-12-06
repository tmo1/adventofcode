# https://adventofcode.com/2026/day/5#part2

buttons = open(0).read()[1:-2].split('] [')


def press(screen, button_):
    if button_[0] == 'o':
        new_screen = oct(int(screen))[2:]
        return '0' if len(new_screen) > 4 else new_screen
    if button_[0] == 'b': return screen[:-1] if len(screen) > 1 else '0'
    if button_[0] == '*':
        new_screen = str(int(screen) * int(button_[1:]))
        return '0' if len(new_screen) > 4 else new_screen
    if button_[0] == '/': return str(int(screen) // int(button_[1:]))
    if '->' in button_:
        k = button_.index('->')
        return screen.replace(button_[:k], button_[k + 2:])
    new_screen = button_ if screen == '0' else screen + button_
    return '0' if len(new_screen) > 4 else new_screen


numbers_pending, numbers_done = {'0'}, set()
while numbers_pending:
    number = numbers_pending.pop()
    numbers_done.add(number)
    for button in buttons:
        new_number = press(number, button)
        if new_number not in numbers_done and new_number not in numbers_pending:
            numbers_pending.add(new_number)
print(sum([int(n) for n in numbers_done]))
