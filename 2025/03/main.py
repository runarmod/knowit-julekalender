from collections import Counter
import numpy as np

counts = np.array(
    [
        [91, 12, 13],
        [87, 24, 7],
        [96, 65, 18],
        [46, 58, 9],
        [4, 3, 11],
        [1, 37, 0],
    ]
)
score = np.array([4445, 3855, 3445, 985, 290, -875])
solution = np.linalg.lstsq(counts, score, rcond=None)[0]
snill_factor, slem_factor, pepperkake_factor = solution

assert abs(abs(snill_factor) - abs(slem_factor * 2)) < 1e-5, (
    "Forholdet mellom snill og slem er ikke 2x"
)
assert pepperkake_factor > 1e-5, "Pepperkaker skal gi bonus"

folk = Counter()
with open("input.txt", encoding="utf-8") as f:
    for line in f.read().splitlines()[1:]:
        navn, snill, slem, pepperkaker = line.split(",")
        folk[navn] += round(
            int(snill) * snill_factor
            + int(slem) * slem_factor
            + int(pepperkaker) * pepperkake_factor
        )

print(
    ",".join(
        f"{name} {score}"
        for name, score in folk.most_common(3) + folk.most_common()[-3:]
    )
)
