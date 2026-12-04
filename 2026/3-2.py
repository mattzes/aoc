from aocd import get_data

puzzle:str = get_data(day=3, year=2026)

forest: list[str] = puzzle.splitlines()

tree_positions: list[tuple[int, int]]= []
for y, line in enumerate(forest):
    for x, char in enumerate(line):
        if char == "#":
            tree_positions.append((y, x))

squares: int = 0
for tree in tree_positions:
    y1, x1 = tree
    for y2, x2 in tree_positions:
        if y1 <= y2 and x1 < x2:
            y3 = y2 + (x2 - x1)
            x3 = x2 - (y2 - y1)
            y4 = y3 + (x3 - x2)
            x4 = x3 - (y3 - y2)
            if (y1, x1) in tree_positions and (y2, x2) in tree_positions and (y3, x3) in tree_positions and (y4, x4) in tree_positions:
                squares += 1

print(squares)