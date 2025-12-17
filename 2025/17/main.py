from collections import Counter, deque

with open("commands.txt") as f:
    commands = f.read().strip().splitlines()


stack = deque()
stage = Counter()

for command in commands:
    match command:
        case "ROLL ROLL ROLL":
            stage["large"] += 1
        case "ROLL ROLL":
            stack.append("medium")
        case "ROLL":
            stack.append("small")
        case "STACK":
            if len(stack) == 0:
                continue
            ball = stack.pop()
            match ball:
                case "medium":
                    if stage["large"] > 0:
                        stage["large"] -= 1
                        stage["half"] += 1
                    else:
                        stack.append(ball)
                case "small":
                    if stage["half"] > 0:
                        stage["half"] -= 1
                        stage["full"] += 1
                    else:
                        stack.append(ball)
                case _:
                    assert False, f"Unknown ball size: {ball}"
        case "HAT":
            if stage["full_carrot"] > 0:
                stage["full_carrot"] -= 1
                stage["complete"] += 1
            elif stage["full"] > 0:
                stage["full"] -= 1
                stage["full_hat"] += 1
        case "CARROT":
            if stage["full_hat"] > 0:
                stage["full_hat"] -= 1
                stage["complete"] += 1
            elif stage["full"] > 0:
                stage["full"] -= 1
                stage["full_carrot"] += 1
        case _:
            assert False, f"Unknown command: {command}"


print(stage["complete"])
