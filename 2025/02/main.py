import string


with open("input.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()


for i in range(len(lines)):
    decoded = []
    for char in lines[i]:
        if char in string.ascii_letters:
            shift = i % 26
            base = ord("a") if char.islower() else ord("A")
            decoded_char = chr((ord(char) - base - shift - 1) % 26 + base)
            print(decoded_char, end="")
        else:
            print(char, end="")
    print()
