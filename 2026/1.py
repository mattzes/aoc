from aocd import get_data

puzzle:str = get_data(day=1, year=2026)
# puzzle:str = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76"""

list_of_ids:list = list(map(int, puzzle.splitlines()))

count:dict = dict((x,list_of_ids.count(x)) for x in set(list_of_ids))

top_ids = sorted(count, key=count.get, reverse=True)[:3]
least_ids = sorted(count, key=count.get, reverse=False)[:3]

print("Solution part 1:")
print(top_ids[0] * top_ids[1] * top_ids[2])

print("Solution part 2:")
print(least_ids[0] * least_ids[1] * least_ids[2])