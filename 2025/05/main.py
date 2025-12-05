from MorseCodePy import decode

with open("input.txt") as f:
    print(
        decode(
            f.read().replace("Hooo", "-").replace("Ho", ".").replace("_", ""),
            language="english",
        )
    )
