from aocd import get_data

puzzle:str = get_data(day=3, year=2026)
# puzzle: str = """#...#
# .....
# ..#.#
# .....
# #.#.#"""

forest: list[str] = puzzle.splitlines()
SIZE: int = len(forest)

squares: int = 0
for y, line in enumerate(forest):
    for x, char in enumerate(line):
        if char == "#":
            dx, dy = x + 1, y + 1
            while dx < SIZE and dy < SIZE:
                if forest[dy][dx] == "#":
                    if forest[dy][x] == "#" and forest[y][dx] == "#":
                        squares += 1
                dx, dy = dx + 1, dy + 1

print(squares)