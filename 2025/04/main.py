from collections import defaultdict, deque

track = open("track.txt").read().strip()

energy = 3000
cost = 5
energy_usage = defaultdict(int, {"S": cost, "B": cost * 2, "D": cost * 3})

prev = deque([], maxlen=2)
for i, t in enumerate(track):
    energy -= energy_usage[t]
    if t == "P":
        energy += sum(prev)
    prev.append(energy_usage[t])

    if energy < 0:
        print(i * 10)
        break
