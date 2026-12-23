# template.py の bit_length を使う。
from C import memset(Ptr[byte], int, int) -> Ptr[byte] as _bit_memset


class RangeAddBIT:  # 区間加算区間和
    def __init__(self, n: int):
        self.n = n
        # b0[i], b1[i] を交互に配置し、同じ添字の参照を 1 キャッシュラインにまとめる。
        b = self.b = List(Array[int](2 * n), 2 * n)
        if n > 0:
            _bit_memset(b.arr.ptr.as_byte(), 0, 2 * n * 8)

    # 初期配列 a から O(n) で構築する場合は __init__ をこちらに差し替える。
    # def __init__(self, a):
    #     n = self.n = len(a)
    #     b = self.b = List(Array[int](2 * n), 2 * n)
    #     if n > 0:
    #         _bit_memset(b.arr.ptr.as_byte(), 0, 2 * n * 8)
    #     p = 0
    #     for i, x in enumerate(a):
    #         d = x - p
    #         p = x
    #         k = i << 1
    #         b[k] -= i * d
    #         b[k | 1] += d
    #         j = i | (i + 1)
    #         if j < n:
    #             jk = j << 1
    #             b[jk] += b[k]
    #             b[jk | 1] += b[k | 1]

    def rangeadd(s, l, r, x):  # [l,r)にxを加算
        b = s.b
        n = s.n
        c = -x * l
        while l < n:
            k = l << 1
            b[k] += c
            b[k | 1] += x
            l |= l + 1
        c = x * r
        while r < n:
            k = r << 1
            b[k] += c
            b[k | 1] -= x
            r |= r + 1

    def _sum(s, i): # 区間 [0, i) の和
        b = s.b
        s0 = s1 = 0
        idx = i - 1
        while idx >= 0:
            k = idx << 1
            s0 += b[k]
            s1 += b[k | 1]
            idx = (idx & (idx + 1)) - 1
        return s0 + s1 * i

    def sum(s, l, r): # 区間 [l, r) の和
        return s._sum(r) - s._sum(l)

    # a[0] + ... + a[x] >= w となる最小の x を O(log n) で求める
    # 各要素は非負であること。w <= 0 なら 0、見つからなければ n
    def lower_bound(s, w):
        if w <= 0:
            return 0

        b = s.b
        n = s.n
        x = -1
        s0 = s1 = 0
        step = 1 << bit_length(n)
        while step:
            nxt = x + step
            if nxt < n:
                k = nxt << 1
                t0 = s0 + b[k]
                t1 = s1 + b[k | 1]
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


class XorBIT:  # 1点XOR区間XOR
    def __init__(self, a):
        d = self.d = a
        n = self.n = len(d)
        for i in range(n):
            j = i | (i + 1)
            if j < n:
                d[j] ^= d[i]

    def add(s, p, x):  # a[p] ^= x
        assert 0 <= p < s.n
        d = s.d
        while p < s.n:
            d[p] ^= x
            p |= p + 1

    def set(s, p, x):
        s.add(p, x ^ s.get(p))

    def get(s, p):
        return s.prod(p, p + 1)

    def prod0(s, r):
        res = 0
        while r:
            res ^= s.d[r - 1]
            r &= r - 1
        return res

    def prod(s, l, r):
        assert 0 <= l <= r <= s.n
        return s.prod0(r) ^ s.prod0(l)


class ExtremumBIT:  # 片方向の更新と区間極値
    def __init__(self, a: list[int], maximize: bool):
        self.maximize = maximize
        self.e = -9223372036854775807 - 1 if maximize else 9223372036854775807
        self.a = a
        n = self.n = len(a)
        op = self.op
        # 内部は 1-indexed。b0[i] は i が右端、b1[i] は i が左端。
        b0 = self.b0 = [self.e] + a
        b1 = self.b1 = b0[:]
        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                b0[j] = op(b0[j], b0[i])
        for i in range(n, 0, -1):
            j = i & (i - 1)
            if j:
                b1[j] = op(b1[j], b1[i])

    def cmp(s, a: int, b: int) -> bool:
        return a > b if s.maximize else a < b

    def op(s, a: int, b: int) -> int:
        return a if s.cmp(a, b) else b

    def set(s, p, x):
        n = s.n
        assert 0 <= p < n
        a, b0, b1, cmp = s.a, s.b0, s.b1, s.cmp
        y = a[p]
        assert cmp(x, y) or x == y
        a[p] = x
        # 親は子の区間を含むので、極値が変わらない時点で止める。
        i = p + 1
        while i <= n and cmp(x, b0[i]):
            b0[i] = x
            i += i & -i
        i = p + 1
        while i and cmp(x, b1[i]):
            b1[i] = x
            i &= i - 1

    def get(s, p):
        assert 0 <= p < s.n
        return s.a[p]

    def prod0(s, r):
        return s.prod(0, r)

    def prod(s, l, r):
        assert 0 <= l <= r <= s.n
        res = s.e
        if l == r:
            return res
        b0, b1, op = s.b0, s.b1, s.op
        l += 1
        while l < r:
            j = l + (l & -l)
            if j > r:
                break
            res = op(res, b1[l])
            l = j
        while l < r:
            res = op(res, b0[r])
            r &= r - 1
        return op(res, s.a[l - 1])


def MinBIT(a: list[int]):
    return ExtremumBIT(a, False)


def MaxBIT(a: list[int]):
    return ExtremumBIT(a, True)
