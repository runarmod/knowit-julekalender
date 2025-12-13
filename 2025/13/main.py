from collections import namedtuple
from itertools import combinations

from sympy import binomial
from tqdm import tqdm, trange

Cake = namedtuple("Cake", ["name", "glede", "todos"])

with open("input.txt", encoding="utf-8") as f:
    info, _cakes = (
        section.split("\n") for section in f.read().strip().split("\n---\n")
    )

time = int(info[0].split("=")[1])
info = {line[0]: int(line[1]) for line in (line.split(":") for line in info[1:])}
cakes = []
for cake in _cakes:
    name, glede, *todos = cake.split()
    cakes.append(Cake(name, int(glede), tuple(todos)))


best = {"score": 0, "cakes": []}
for k in trange(len(info)):
    for c in tqdm(
        combinations(info.keys(), k + 1),
        leave=False,
        total=int(binomial(len(info), k + 1)),
    ):
        total_weight = sum(info[ck] for ck in c)
        if total_weight > time:
            continue
        score, cake_list = 0, []
        for cake in cakes:
            if all(todo in c for todo in cake.todos):
                score += cake.glede
                cake_list.append(cake.name)
        if score > best["score"]:
            best["score"] = score
            best["cakes"] = cake_list

print(f'{best["score"]},{",".join(sorted(best["cakes"]))}')
