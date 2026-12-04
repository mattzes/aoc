from aocd import get_data

puzzle:str = get_data(day=2, year=2026)
# puzzle: str = "roygbvroygbvroygbv" # 103

order: str = "vbgyo"
puzzle += "r"
count:dict = dict((x,puzzle.count(x)) for x in set(puzzle))

distance = 0
for n in count.values():
    distance += (n - 1) * 6

dx = 5
for char in order:
    if char in count.keys():
        distance += dx
        dx = 5
    else:
        dx -= 1

print(distance)