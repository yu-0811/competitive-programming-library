class LinearImos:
    def __init__(self, n: int, mod: Optional[int] = None):
        self.n = n
        self.mod = mod
        self.delta = [0] * (n + 2)

    # 半開区間 [l, r) の各 i に a*i + b を加算
    def add_linear(self, l, r, a, b):
        self.add_arithmetic(l, r, a * l + b, a)

    # 半開区間 [l, r) に初項 start、公差 diff の等差数列を加算
    def add_arithmetic(self, l, r, start, diff):
        if l >= r:
            return
        delta = self.delta
        stop = start + (r - l) * diff
        delta[l] += start
        delta[l + 1] += diff - start
        delta[r] -= stop
        delta[r + 1] += stop - diff

    def build(self):
        res = [0] * self.n
        delta = self.delta
        slope = value = 0
        for i in range(self.n):
            slope += delta[i]
            value += slope
            res[i] = value
        modulus = self.mod
        if modulus is not None:
            mod = unwrap(modulus)
            for i in range(self.n):
                r = res[i] % mod
                res[i] = r + mod if r < 0 else r
        return res
