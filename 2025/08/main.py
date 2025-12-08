import re

from sympy import isprime


def is_gledesspreder(num: int) -> bool:
    sum_siffer = 0
    n_copy = num
    while n_copy > 0:
        sum_siffer += n_copy % 10
        n_copy //= 10

    if num % sum_siffer != 0:
        return False

    return isprime(num // sum_siffer)


with open("input.txt") as f:
    print(sum(map(is_gledesspreder, map(int, re.findall(r"\d+", f.read())))))
