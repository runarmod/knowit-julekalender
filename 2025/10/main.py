import re
from collections import Counter, namedtuple

Julebrusmaskin = namedtuple(
    "Julebrusmaskin", ["navn", "temperatur", "vann", "kullsyre"]
)
line_pattern = re.compile(
    r"Maskin ([\w ]+), temperatur (\d+)C, vann (\d+)L, kullsyre (\d+)L"
)

julebrusmaskiner = []
with open("julebrusmaskiner.txt") as f:
    for navn, *tall in line_pattern.findall(f.read()):
        julebrusmaskiner.append(Julebrusmaskin(navn, *map(int, tall)))


def produksjonsvolum(maskin: Julebrusmaskin) -> int:
    if not (
        95 <= maskin.temperatur <= 105
        and 400 <= maskin.vann <= 1500
        and 300 <= maskin.kullsyre <= 500
    ):
        return 0

    volum = maskin.vann - 100
    volum += maskin.kullsyre // 10
    if maskin.temperatur >= 100:
        volum -= volum // 40
    return volum


produsert = Counter()
for maskin in julebrusmaskiner:
    produsert[maskin.navn] += produksjonsvolum(maskin)

print(sum(produsert.values()), produsert.most_common(1)[0][0])
