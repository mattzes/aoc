puzzle: str = "[oct] [*7] [4] [0->3] [9] [*6] [1->9] [/3] [bksp]"

buttons = puzzle.split(" ")
display_numbers = set()

combos = []
current = [[]]
for _ in range(3):
    new_combos = []
    for combo in current:
        for button in buttons:
            new_combos.append(combo + [button])
    current = new_combos
    combos += current

for combo in combos:
    display_number = 0
    for button in combo:
        match button:
            case "[oct]":
                display_number = int(oct(display_number)[2:])
            case "[*7]":
                display_number *= 7
            case "[4]":
                display_number = int(str(display_number) + "4")
            case "[0->3]":
                display_number = int(str(display_number).replace("0", "3"))
            case "[9]":
                display_number = int(str(display_number) + "9")
            case "[*6]":
                display_number *= 6
            case "[1->9]":
                display_number = int(str(display_number).replace("1", "9"))
            case "[/3]":
                display_number = int(display_number / 3)
            case "[bksp]":
                if display_number < 10:
                    display_number = 0
                else:
                    display_number = int(str(display_number)[:-1])

    display_numbers.add(display_number)

print(sum(display_numbers))