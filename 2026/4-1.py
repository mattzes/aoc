from aocd import get_data

puzzle:str = get_data(day=4, year=2026)
# puzzle:str = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""

puzzle = puzzle.splitlines()

def get_len_shortest_sequence(barcode: str) -> int:
    for n in range(1, len(barcode)):
        instruction: str = barcode[:n]
        repeated_instructions: str = instruction * len(barcode)
        if repeated_instructions.startswith(barcode):
            return n
    return len(barcode)

def get_combinations(colors: set, damage: int) -> list:
    combos: list = [""]
    for _ in range(damage):
        new_combos = []
        for combo in combos:
            for color in colors:
                new_combos.append(combo + color)
        combos = new_combos
    return combos

def get_question_mark_positions(barcode: str) -> list:
    positions: list = []
    for i in range(len(barcode)):
        if barcode[i] == "?":
            positions.append(i)
    return positions

def find_shortest_sequence(barcode: str) -> int:
    number_of_questionmarks: int = barcode.count("?")
    question_mark_positions: list = get_question_mark_positions(barcode)
    combos: list = get_combinations(set(barcode) - set("?"), number_of_questionmarks)
    repaired_barcode = list(barcode)
    
    shortest_sequence: int = len(barcode)
    for combo in combos:
        for i in range(number_of_questionmarks):
            repaired_barcode[question_mark_positions[i]] = combo[i]
        len_of_sequence: int = get_len_shortest_sequence("".join(repaired_barcode))
        if len_of_sequence < shortest_sequence:
            shortest_sequence = len_of_sequence
    return shortest_sequence

instructions: int = 0
for barcode in puzzle:
    if "?" not in barcode:
        instructions += get_len_shortest_sequence(barcode)
    elif len(set(barcode)) <= 2:
        instructions += 1
    else:
        instructions += find_shortest_sequence(barcode)

print(instructions)