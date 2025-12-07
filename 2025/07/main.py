import itertools
from collections import defaultdict


def char_positions[T](line: list[T]) -> dict[T, set[int]]:
    w = len(line)

    positions = defaultdict(set)
    for x in range(w):
        positions[line[x]].add(x)

    return positions


def troll_i_ord(word) -> bool:
    positions = char_positions(word)
    for positions in itertools.product(
        positions["t"], positions["r"], positions["o"], positions["l"], positions["l"]
    ):
        if sorted(positions) != list(positions):
            continue
        if any(b - a in [0, 1] or b - a > 6 for a, b in zip(positions, positions[1:])):
            continue

        return True
    return False


def nisse_i_ord(word) -> bool:
    if word[0] == "n" or word[-1] == "e":
        return False

    positions = char_positions(word)
    for positions in itertools.product(
        positions["n"], positions["i"], positions["s"], positions["s"], positions["e"]
    ):
        if sorted(positions) != list(positions):
            continue
        if any(b - a == 0 or b - a > 3 for a, b in zip(positions, positions[1:])):
            continue
        return True
    return False


with open("ordliste.txt", encoding="utf-8") as f:
    words = f.read().strip().splitlines()

print(sum(troll_i_ord(word) + nisse_i_ord(word) for word in words))
