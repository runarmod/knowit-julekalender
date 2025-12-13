from collections import namedtuple

Cake = namedtuple("Cake", ["name", "glede", "todos"])

with open("input.txt", encoding="utf-8") as f:
    info, _cakes = (
        section.split("\n") for section in f.read().strip().split("\n---\n")
    )

max_time = int(info[0].split("=")[1])
info = {line[0]: int(line[1]) for line in (line.split(":") for line in info[1:])}
cakes = []
for cake in _cakes:
    name, glede, *todos = cake.split()
    cakes.append(Cake(name, int(glede), tuple(todos)))


def knapsack(steps: frozenset[str], recepies: tuple[Cake, ...]):
    if len(recepies) == 0:
        return 0, tuple()
    r, *rs = recepies
    rs = tuple(rs)

    new_steps = steps | frozenset(r.todos)
    glede_without, recepies_without = knapsack(steps, rs)

    used_time = sum(map(lambda step: info[step], new_steps))
    if used_time > max_time:
        return glede_without, recepies_without
    glede_with, recepies_with = knapsack(new_steps, rs)
    glede_with += r.glede
    recepies_with = (r,) + recepies_with
    if glede_with > glede_without:
        return glede_with, recepies_with
    return glede_without, recepies_without


best_glede, oppskrifter = knapsack(frozenset(), tuple(cakes))
print(f'{best_glede},{",".join(sorted(map(lambda o: o.name, oppskrifter)))}')
