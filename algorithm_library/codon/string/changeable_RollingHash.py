# RollingHash.py と Segtree.py を併用する。法は 2^61 - 1。
def _rolling_hash_add(a: int, b: int) -> int:
    result = a + b
    return result - _ROLLING_HASH_MOD if result >= _ROLLING_HASH_MOD else result


class changeable_RollingHash:
    def __init__(self, text: str, base: int = 1237):
        self.n = n = len(text)
        self.powers = powers = [1] * (n + 1)
        self.inverse_powers = inverse_powers = [1] * (n + 1)
        exp, factor, inverse = _ROLLING_HASH_MOD - 2, base, 1
        while exp:
            if exp & 1:
                inverse = _rolling_hash_mul_add(inverse, factor, 0)
            factor = _rolling_hash_mul_add(factor, factor, 0)
            exp >>= 1
        for i in range(n):
            powers[i + 1] = _rolling_hash_mul_add(powers[i], base, 0)
            inverse_powers[i + 1] = _rolling_hash_mul_add(inverse_powers[i], inverse, 0)
        values = [_rolling_hash_mul_add(ord(c) + 1, powers[n - i - 1], 0) for i, c in enumerate(text)]
        self.seg = segtree(values, _rolling_hash_add, 0)

    def change(s, x: int, c: str):
        value = _rolling_hash_mul_add(ord(c) + 1, s.powers[s.n - x - 1], 0)
        s.seg.set(x, value)

    def get_hash(s, l: int, r: int) -> int:
        return _rolling_hash_mul_add(s.seg.prod(l, r), s.inverse_powers[s.n - r], 0)
