# ax + by = gcd(a, b) を満たす gcd(a, b), x, y。
def extGCD(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return abs(a), -1 if a < 0 else 1, 0
    g, s, t = extGCD(b, a % b)
    return g, t, s - a // b * t


def modinv(a: int, m: int) -> int:
    g, x, _ = extGCD(a, m)
    assert g == 1
    x %= m
    return x + m if x < 0 else x


def modlin(a: int, b: int, m: int) -> Optional[int]:
    g, x, _ = extGCD(a, m)
    if b % g:
        return None
    modulus = m // g
    residue = int(Int[128](x) * Int[128](b // g) % Int[128](modulus))
    return residue + modulus if residue < 0 else residue


# m が 64 ビット符号付き整数に収まる場合の中国剰余定理。
# 解は (r, m)、存在しなければ None。
def chineseRem(B: list[int], M: list[int]) -> Optional[tuple[int, int]]:
    r, m = 0, 1
    for b, modulus in zip(B, M):
        g, x, _ = extGCD(m, modulus)
        diff = Int[128](b) - Int[128](r)
        if diff % Int[128](g):
            return None
        q = modulus // g
        k = int(diff // Int[128](g) * Int[128](x) % Int[128](q))
        r += m * (k + q if k < 0 else k)
        m *= q
    return r, m
