from collections import deque
from copy import deepcopy
import re

round_names = ["rund", "sylinder"]

gaver = re.findall(
    r"Gave ([A-Z]), ([\w ]+), (\d)",
    open("input.txt", encoding="utf-8").read().strip(),
)
gaver = {name: (shape, int(weight)) for name, shape, weight in gaver}

start = (tuple(gaver.keys()), tuple(), tuple(), tuple(), tuple())


def valid_stack(stack: list[str]) -> bool:
    for g1, g2 in zip(stack, stack[1:]):
        gave1, gave2 = gaver[g1], gaver[g2]
        if gave1[1] < gave2[1]:
            return False
        if gave1[0] in round_names and gave2[0] in round_names:
            return False
    return True


def valid_carry(stack: list[str]) -> bool:
    if len(stack) > 3:
        return False
    if sum(gaver[gave][1] for gave in stack) > 10:
        return False
    return valid_stack(stack)


visited = set()

most_last = 0
q = deque([(start, "")])
while q:
    state, path = q.popleft()

    if len(state[-1]) == len(gaver):
        print(path.strip())
        break

    if state in visited:
        continue
    visited.add(state)

    for src in range(5):
        src_stack = state[src]

        if len(state[src]) == 0:
            continue

        for count in range(1, min(3, len(src_stack)) + 1):
            carry_stack = src_stack[-count:]
            if not valid_carry(carry_stack):
                continue

            for dst in range(5):
                if src == dst:
                    continue

                dst_stack = state[dst]
                new_dst_stack = dst_stack + carry_stack
                if not valid_stack(new_dst_stack):
                    continue

                new_state = list(deepcopy(state))
                new_state[src] = tuple(src_stack[:-count])
                new_state[dst] = tuple(new_dst_stack)

                extra_path = f" [{','.join(carry_stack)}] {src} > {dst}."
                q.append((tuple(new_state), path + extra_path))
