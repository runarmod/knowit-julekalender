from collections import Counter
import numpy as np

TEST = False

content = [
    [c for c in line]
    for line in open(f"{'test'if TEST else ''}input.txt")
    .read()
    .strip("\n")
    .replace("\n\n", "\n")
    .split("\n")
]
content = np.array(content)

w, h = (5, 5) if TEST else (20, 10)
gap = 5 if TEST else 3

counter = Counter()
cards = []

for start_y in range(0, len(content), h):
    for start_x in range(0, len(content[0]), w + gap):
        card = tuple(
            tuple(line)
            for line in content[start_y : start_y + h, start_x : start_x + w]
        )
        cards.append(card)
        counter[card] += 1

most_common = counter.most_common(1)[0][0]
result = ""
for i, card in enumerate(cards, start=1):
    if card == most_common:
        result += str(i)

print(result)
