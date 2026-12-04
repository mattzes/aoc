from aocd import get_data

puzzle:str = get_data(day=2, year=2026)
# puzzle:str = "obbvb" #16
# puzzle:str = "roygbv" #11
# puzzle:str = "vbgyor" #30
# puzzle:str = "vvvvvv" #35


letter_to_value: dict = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}


distance = 0
last_char = "r"
for current_char in puzzle:
    increment = (6 + letter_to_value[current_char] - letter_to_value[last_char]) % 6
    distance += increment if increment != 0 else 6
    last_char = current_char

print(distance)