import string

with open("input.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()

alphabet_lower = string.ascii_lowercase + "æøå"
alphabet_upper = string.ascii_uppercase + "ÆØÅ"

alphabet = alphabet_lower + alphabet_upper

for i, line in enumerate(lines):
    shift = i + 1
    for char in line:
        decoded_char = alphabet[(alphabet.index(char) - shift) % len(alphabet)]
        print(decoded_char, end="")
