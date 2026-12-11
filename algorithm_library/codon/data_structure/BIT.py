# template.py の bit_length を使う。
class RangeAddBIT:  # 区間加算区間和
    def __init__(self, n: int):
        self.n = n
        self.bit = [[0] * n for _ in range(2)]

    # 初期配列 a から O(n) で構築する場合は __init__ をこちらに差し替える。
    # def __init__(self, a):
    #     n = self.n = len(a)
    #     b0, b1 = self.bit = [[0] * n, [0] * n]
    #     p = 0
    #     for i, x in enumerate(a):
    #         d = x - p
    #         p = x
    #         b0[i] -= i * d
    #         b1[i] += d
    #         j = i | (i + 1)
    #         if j < n:
    #             b0[j] += b0[i]
    #             b1[j] += b1[i]

    def rangeadd(s, l, r, x):  # [l,r)にxを加算
        b0, b1 = s.bit
        n = s.n
        c = -x * l
        while l < n:
            b0[l] += c
            b1[l] += x
            l |= l + 1
        c = x * r
        while r < n:
            b0[r] += c
            b1[r] -= x
            r |= r + 1

    def _sum(s, i): # 区間 [0, i) の和
        b0, b1 = s.bit
        s0 = s1 = 0
        idx = i - 1
        while idx >= 0:
            s0 += b0[idx]
            s1 += b1[idx]
            idx = (idx & (idx + 1)) - 1
        return s0 + s1 * i

    def sum(s, l, r): # 区間 [l, r) の和
        return s._sum(r) - s._sum(l)

    # a[0] + ... + a[x] >= w となる最小の x を O(log n) で求める
    # 各要素は非負であること。w <= 0 なら 0、見つからなければ n
    def lower_bound(s, w):
        if w <= 0:
            return 0

        b0, b1 = s.bit
        n = s.n
        x = -1
        s0 = s1 = 0
        step = 1 << bit_length(n)
        while step:
            nxt = x + step
            if nxt < n:
                t0 = s0 + b0[nxt]
                t1 = s1 + b1[nxt]
                if t0 + t1 * (nxt + 1) < w:
                    x, s0, s1 = nxt, t0, t1
            step >>= 1
        return x + 1


class BIT:  # 1点加算区間和
    def __init__(self, a):
        d = self.d = a
        n = self.n = len(d)
        for i in range(n):
            j = i | (i + 1)
            if j < n:
                d[j] += d[i]

    def add(s, p, x):
        assert 0 <= p < s.n
        d = s.d
        while p < s.n:
            d[p] += x
            p |= p + 1

    def set(s, p, x):
        s.add(p, x - s.get(p))

    def get(s, p):
        return s.prod(p, p + 1)

    def prod0(s, r):
        res = 0
        while r:
            res += s.d[r - 1]
            r &= r - 1
        return res

    def prod(s, l, r):
        assert 0 <= l <= r <= s.n
        return s.prod0(r) - s.prod0(l)
