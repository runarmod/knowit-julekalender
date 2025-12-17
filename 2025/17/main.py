from collections import Counter


with open("commands.txt") as f:
    commands = f.read().strip().splitlines()


stage = Counter()
count = 0

for command in commands:
    match command:
        case "ROLL ROLL ROLL":
            stage["large"] += 1
        case "ROLL ROLL":
            stage["medium"] += 1
        case "ROLL":
            stage["small"] += 1
        case "STACK":
            if stage["small"] > 0 and stage["half"] > 0:
                stage["small"] -= 1
                stage["half"] -= 1
                stage["full"] += 1
            elif stage["medium"] > 0 and stage["large"] > 0:
                stage["medium"] -= 1
                stage["large"] -= 1
                stage["half"] += 1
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

print(stage["complete"] - 1)  # One snowman melts??
