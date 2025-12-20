from collections import namedtuple

import z3

godterier = (
    line.split(",")
    for line in open("input.txt", encoding="utf-8").read().strip().splitlines()
)

Godteri = namedtuple(
    "Godteri",
    ["name", "pris", "vekt", "sukker", "maks_vekt", "min_bokser", "z3_variable"],
)

godterier = [
    Godteri(
        name,
        int(price),
        float(weight),
        int(sugar) / 100 * float(weight),
        int(max_weight),
        int(min_boxes),
        z3.Int(name),
    )
    for name, price, weight, sugar, max_weight, min_boxes in godterier
]

opt = z3.Optimize()

# Pris:
price = sum(godteri.pris * godteri.z3_variable for godteri in godterier)
opt.add(price <= 50000)

for godteri in godterier:
    # Minimum bokser:
    opt.add(godteri.z3_variable >= godteri.min_bokser)

    # Maks vekt:
    opt.add(godteri.z3_variable * godteri.vekt <= godteri.maks_vekt)


# Sukkerinnhold (objektsfunksjon):
opt.maximize(sum(godteri.z3_variable * godteri.sukker for godteri in godterier))

assert opt.check() == z3.sat
model = opt.model()

box_counts = (f"{godteri.name}:{model[godteri.z3_variable]}" for godteri in godterier)
print(model.evaluate(price), *box_counts, sep=",")
