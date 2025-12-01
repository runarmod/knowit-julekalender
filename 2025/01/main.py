from collections import deque

with open("logg.txt", encoding="utf-8") as f:
    data = f.read().strip().split("\n")


key = ""

q = deque([])

for line in data:
    if line == "COUNT":
        key += str(len(q))[-1]
    elif line == "PROCESS":
        try:
            key += q.popleft()[0]
        except IndexError:
            key += "X"
    elif line.startswith("ADD "):
        q.append(line[4:])
    else:
        assert False, f"Unknown command '{line}'"

print(key)
