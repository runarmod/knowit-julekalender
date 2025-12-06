from collections import deque


grids = [
    subgrid.strip().split("\n")
    for subgrid in open("perfeksjonsruten.txt").read().strip().split(";")
]

s = 0
for grid in grids:
    try:
        start = next(
            (x, y)
            for y, row in enumerate(grid)
            for x, val in enumerate(row)
            if val == "S"
        )
    except StopIteration:
        continue

    q = deque([(start, 0)])
    visited = set()
    while q:
        (x, y), dist = q.popleft()
        if grid[y][x] == "*":
            s += dist
            break
        if (x, y) in visited:
            continue
        visited.add((x, y))
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if nx in range(len(grid[0])) and ny in range(len(grid)):
                if grid[ny][nx] != "#":
                    q.append(((nx, ny), dist + 1))

print(s)
