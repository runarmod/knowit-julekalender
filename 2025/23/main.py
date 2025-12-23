from functools import cache
from itertools import starmap

grid = open("input.txt").read().strip().splitlines()
goal = (len(grid[-1]) - 1, len(grid) - 1)


@cache
def num_ways_to_goal(x: int, y: int) -> int:
    if y not in range(len(grid)) or x not in range(len(grid[y])) or grid[y][x] == "x":
        return 0

    if goal == (x, y):
        return 1

    return sum(starmap(num_ways_to_goal, ((x + 1, y), (x, y + 1), (x + 1, y + 1))))


print(num_ways_to_goal(0, 0))
