print(
    (
        lambda re: lambda words: len(
            re.findall(r"t.{1,5}r.{1,5}o.{1,5}l.{1,5}l", words, flags=re.MULTILINE)
        )
        + len(
            re.findall(
                r"^[^n].*n.{0,2}i.{0,2}s.{0,2}s.{0,2}e.*[^e]$",
                words,
                flags=re.MULTILINE,
            )
        )
    )(__import__("re"))(open("ordliste.txt", encoding="utf-8").read().strip())
)
