from itertools import product
import networkx as nx

grids = (
    subgrid.strip().split("\n")
    for subgrid in open("perfeksjonsruten.txt").read().strip().split(";")
)

total = 0
for grid in grids:
    w, h = len(grid[0]), len(grid)
    G = nx.grid_graph(dim=[w, h])
    G.remove_nodes_from(
        (x, y) for x, y in product(range(w), range(h)) if grid[y][x] == "#"
    )

    start = goal = None
    for x, y in product(range(w), range(h)):
        start = (x, y) if grid[y][x] == "S" else start
        goal = (x, y) if grid[y][x] == "*" else goal
        if start and goal:
            total += nx.shortest_path_length(G, start, goal)
            break

print(total)
