print(
    "".join(
        __import__("re").findall(
            r"[aeiouy]|(?<=\d.)[bcdfghjklmnpqrstvwxz](?=.\d)|[^\d\w]",
            open("input.txt").read().strip(),
        )
    )
)
