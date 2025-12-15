import math


LAST_YEAR = 167772150
THIS_YEAR = 149848566


def biter_luke(luke: int) -> int:
    return 2 ** (luke - 1)


biter_totalt = sum(map(biter_luke, range(1, 25)))

sjokolade_vekt = LAST_YEAR / biter_totalt
mockulade_vekt = sjokolade_vekt * (1 - 0.3)
assert math.isclose(sjokolade_vekt, round(sjokolade_vekt), abs_tol=1e-9)
assert math.isclose(mockulade_vekt, round(mockulade_vekt), abs_tol=1e-9)
sjokolade_vekt = round(sjokolade_vekt)
mockulade_vekt = round(mockulade_vekt)

differanse = LAST_YEAR - THIS_YEAR
mockulade_biter = differanse // (sjokolade_vekt - mockulade_vekt)
sjokloade_biter = biter_totalt - mockulade_biter

assert mockulade_biter + sjokloade_biter == biter_totalt
assert mockulade_biter * mockulade_vekt + sjokloade_biter * sjokolade_vekt == THIS_YEAR

remaining_biter = mockulade_biter

mockulade_bit_luker = []
for i in reversed(range(1, 25)):
    luke_biter = biter_luke(i)
    if remaining_biter >= luke_biter:
        mockulade_bit_luker.append(i)
        remaining_biter -= luke_biter
assert remaining_biter == 0


print(
    f"SjokoladeMg:{sjokolade_vekt},"
    f"MockuladeMg:{mockulade_vekt},"
    f"AntallMockulader:{mockulade_biter},"
    f"Luker:{','.join(map(str, sorted(mockulade_bit_luker)))}"
)
