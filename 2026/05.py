# https://adventofcode.com/2026/day/5

buttons = open(0).read()[1:-2].split('] [') + ['-']


def press(screen, button):
    if button == '-': return screen
    if button[0] == 'o': return oct(int(screen))[2:]
    if button[0] == 'b': return screen[:-1] if len(screen) > 1 else '0'
    if button[0] == '*': return str(int(screen) * int(button[1:]))
    if button[0] == '/': return str(int(screen) // int(button[1:]))
    if '->' in button:
        k = button.index('->')
        return screen.replace(button[:k], button[k+2:])
    return button if screen == '0' else screen + button


def combination(screen, depth):
    if depth == 0:
        numbers.add(screen)
        return
    for button in buttons:
        combination(press(screen, button), depth - 1)


numbers = set()
combination('0', 3)
print(sum([int(n) for n in numbers]))
