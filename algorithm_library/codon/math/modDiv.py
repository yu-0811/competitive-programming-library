# extGCD.py の modinv を使う。
def modDiv(P: int, Q: int, mod: int) -> int:
    x = int(Int[128](P) * Int[128](modinv(Q, mod)) % Int[128](mod))
    return x + mod if x < 0 else x


def max_leq_congruent(R: int, r: int, m: int) -> int:
    d = int((Int[128](R) - Int[128](r)) % Int[128](m))
    return R - (d + m if d < 0 else d)


def min_geq_congruent(L: int, r: int, m: int) -> int:
    d = int((Int[128](r) - Int[128](L)) % Int[128](m))
    return L + (d + m if d < 0 else d)
