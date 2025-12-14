import re
import networkx as nx

G = nx.DiGraph()
G.add_edges_from(
    (f, t, {"weight": int(d)})
    for f, t, d in re.findall(
        r"(R\d+) -> (R\d+) \((\d+)\)", open("input.txt").read().strip()
    )
)

best_time = float("inf")
best_loop = []
for cycle in nx.simple_cycles(G):
    time = sum(G[f][t]["weight"] for f, t in zip(cycle, cycle[1:] + cycle[:1]))
    if time < best_time:
        best_time = time
        best_loop = cycle

lowest_index = min(best_loop, key=lambda x: int(x[1:]))
while best_loop[0] != lowest_index:
    best_loop = best_loop[1:] + best_loop[:1]

print(f"{' -> '.join(best_loop)} -> {best_loop[0]} ({best_time})")
