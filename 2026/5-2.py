puzzle: str = "[oct] [*7] [4] [0->3] [9] [*6] [1->9] [/3] [bksp]"

buttons = puzzle.split(" ")
display_numbers = set()

def press(display_number, button):
    match button:
        case "[oct]":
            next_display_number = int(oct(display_number)[2:])
        case "[*7]":
            next_display_number = display_number * 7
        case "[4]":
            next_display_number = int(str(display_number) + "4")
        case "[0->3]":
            next_display_number = int(str(display_number).replace("0", "3"))
        case "[9]":
            next_display_number = int(str(display_number) + "9")
        case "[*6]":
            next_display_number = display_number * 6
        case "[1->9]":
            next_display_number = int(str(display_number).replace("1", "9"))
        case "[/3]":
            next_display_number = display_number // 3
        case "[bksp]":
            if display_number < 10:
                next_display_number = 0
            else:
                next_display_number = int(str(display_number)[:-1])
    if next_display_number > 9999:
        return display_number
    return next_display_number


todo = [0]
while todo:
    display_number = todo.pop()
    for button in buttons:
        next_display_number = press(display_number, button)
        if next_display_number not in display_numbers:
            display_numbers.add(next_display_number)
            todo.append(next_display_number)

print(sum(display_numbers))