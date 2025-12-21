from itertools import cycle
import string


alphabet = string.ascii_uppercase + "ÆØÅ"


def vigenere_decode(plain, key, alphabet=alphabet):
    key_stream = cycle(key)
    for p in plain:
        if p not in alphabet:
            yield p
            continue
        k = next(key_stream)
        index = alphabet.index(p) - alphabet.index(k)
        yield alphabet[index % len(alphabet)]


encoded = "JUTGR PCUJWPGT XRN QRWYGT"

key1 = "".join(vigenere_decode("VÆFUPO", "RUDOLF", alphabet))
print(f"{key1=}")
print("".join(vigenere_decode(encoded, key1, alphabet)))

key2 = "".join(vigenere_decode("VEFZSPIUHRZ", "RØDTOGGRØNN", alphabet))
print(f"{key2=}")
print("".join(vigenere_decode(encoded, key2, alphabet)))

guess3 = "FORANGARA"
key3 = "".join(
    vigenere_decode(encoded.replace(" ", "")[: len(guess3)], guess3, alphabet)
)
print(f"{key3=}")
print("".join(vigenere_decode(encoded, key3, alphabet)))

"""FORAN GARASJEN TIL NISSEN"""


# Etter oppgaven er løst:
print()
motto = "Både snille og slemme barn fortjener en fin julekveld"
lengths = map(len, motto.split())

key_stream = cycle(lengths)
for i, c in enumerate(encoded):
    if c not in alphabet:
        print(c, end="")
        continue
    print(
        alphabet[(alphabet.index(c) - next(key_stream)) % len(alphabet)],
        end="",
    )
print()
