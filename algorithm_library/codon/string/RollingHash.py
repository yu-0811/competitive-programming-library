_ROLLING_HASH_MOD = (1 << 61) - 1


def _rolling_hash_mul_add(a: int, b: int, c: int) -> int:
    product = UInt[128](a) * UInt[128](b) + UInt[128](c)
    # 2^61 ≡ 1 (mod 2^61 - 1)
    folded = int((product >> UInt[128](61)) + (product & UInt[128](_ROLLING_HASH_MOD)))
    return folded - _ROLLING_HASH_MOD if folded >= _ROLLING_HASH_MOD else folded


class RollingHash:
    # 法は 2^61 - 1。比較する文字列には同じ底 2 <= base < 2^61 - 1 を使う。
    def __init__(self, s: str, base: int = 1237):
        self.base = base
        self.hashes = [0]
        self.powers = [1]
        self.reset(s)

    # 同じ底の次の文字列に切り替える。計算済みの底の累乗を再利用する。
    def reset(self, s: str):
        n = len(s)
        hashes = self.hashes = [0] * (n + 1)
        powers, base = self.powers, self.base
        while len(powers) <= n:
            powers.append(_rolling_hash_mul_add(powers[-1], base, 0))
        for i, c in enumerate(s):
            hashes[i + 1] = _rolling_hash_mul_add(hashes[i], base, ord(c) + 1)

    def get_hash(self, l: int, r: int) -> int:  # [l, r)
        value = self.hashes[r] - _rolling_hash_mul_add(self.hashes[l], self.powers[r - l], 0)
        return value + _ROLLING_HASH_MOD if value < 0 else value
