from collections import namedtuple
from functools import cache

Pakke = namedtuple("Pakke", ["navn", "vekt", "glede"])

maks_vekt, *pakker = open("input.txt", encoding="utf-8").read().strip().splitlines()
maks_vekt = int(maks_vekt)
pakker = tuple(
    Pakke(pakke[0], *map(int, pakke[1:]))
    for pakke in (pakke.split(",") for pakke in pakker)
)


@cache
def maks_glede(pakker: tuple[Pakke, ...], tillatt_vekt: int) -> int:
    if len(pakker) == 0 or tillatt_vekt < 0:
        return 0, 0
    new_pakker = tuple(pakker[1:])
    pakke = pakker[0]

    best_glede, best_antall = maks_glede(new_pakker, tillatt_vekt)
    if tillatt_vekt - pakke.vekt >= 0:
        glede, antall = maks_glede(new_pakker, tillatt_vekt - pakke.vekt)
        glede += pakke.glede
        antall += 1
        # Jeg tolker oppgaven egt som at vi skal glede flest barn, og maksimere total glede for det antallet, men det skal vi vist ikke
        # I såfall mener jeg følgende utkommenterte linje skal brukes
        # if antall > best_antall or (antall == best_antall and glede > best_glede):
        if glede > best_glede or (glede == best_glede and antall > best_antall):
            best_glede, best_antall = glede, antall

    return best_glede, best_antall


print(",".join(map(str, maks_glede(pakker, maks_vekt))))
