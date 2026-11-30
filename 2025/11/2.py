from aocd import get_data

puzzle: str = get_data(day=11, year=2025)
# puzzle: str = """svr: aaa bbb
# aaa: fft
# fft: ccc
# bbb: tty
# tty: ccc
# ccc: ddd eee
# ddd: hub
# hub: fff
# eee: dac
# dac: fff
# fff: ggg hhh
# ggg: out
# hhh: out"""


routes = {}
for line in puzzle.splitlines():
    key, value = line.split(":")
    routes[key] = value.split()

ans = 0
for l in routes.values():
    if "out" in l:
        ans += 1

# stack = [(value, set()) for value in routes['svr']]
# while stack:
#     key, tracking  = stack.pop(0)
#     values = routes[key]
    
    
#     for value in values:
#         if value == "out" and set(['fft', 'dac']).issubset(tracking):
#             ans += 1
#         elif value == "out":
#             pass
#         else:
#             new_tracking = set()
#             new_tracking.update(tracking)
#             if value in ['fft', 'dac']:
#                 new_tracking.add(value)
#             stack.append((value, new_tracking))
    

print(f'Solution {ans}')