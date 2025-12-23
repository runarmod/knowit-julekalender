from functools import cache
from itertools import starmap

grid = [[c for c in line] for line in open("input.txt").read().strip().splitlines()]

start = next(
    (x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == "A"
)
goal = next(
    (x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == "B"
)


@cache
def num_ways(x: int, y: int) -> int:
    if not (y in range(len(grid)) and x in range(len(grid[y]))) or grid[y][x] == "x":
        return 0

    if (x, y) == goal:
        return 1

    return sum(starmap(num_ways, ((x + 1, y), (x, y + 1), (x + 1, y + 1))))


print(num_ways(*start))
