# template.py の bit_length を使う。
from bisect import bisect_left


@tuple
class _WaveletLevel:
    bit: int
    mid: int
    blocks: list[tuple[u64, int]]

    def rank0(s, l: int, r: int) -> tuple[int, int]:
        # ビット列とその直前までの累積個数を同じ場所から読む。
        left, a = s.blocks[l >> 6]
        right, b = s.blocks[r >> 6]
        a += (left & ((u64(1) << u64(l & 63)) - u64(1))).popcnt()
        b += (right & ((u64(1) << u64(r & 63)) - u64(1))).popcnt()
        return a, b


class WaveletMatrix:
    """静的な配列の半開区間 [l, r) に対する順位・個数クエリ。

    値の種類数を σ として、構築 O(n log(σ+1))、
    各クエリ O(log(σ+1))。値は比較・ハッシュ可能なものに限る。
    """

    def __init__(self, data: list[T], T: type):
        self.n = n = len(data)
        self.values: list[T] = []
        self.rank: dict[T, int] = {x: 0 for x in data}
        a: list[int] = []
        # 整数の値域が狭ければ最小値を引くだけで、座標圧縮に比べて高々 1 段増える。
        if isinstance(data, list[int]) and n:
            lo, hi = min(self.rank), max(self.rank)
            if Int[128](hi) - Int[128](lo) < Int[128](2 * len(self.rank)):
                self.values = [lo + i for i in range(hi - lo + 1)]
                a = [x - lo for x in data]
                self.rank = {}
        if not self.values:
            self.values = sorted(self.rank)
            for i, x in enumerate(self.values):
                self.rank[x] = i
            a = [self.rank[x] for x in data]
        self.levels: list[_WaveletLevel] = []
        ones = Array[int](n)
        num_blocks = (n >> 6) + 1
        for shift in range(bit_length(max(0, len(self.values) - 1)) - 1, -1, -1):
            # r = n でも参照できるよう、末尾の空ブロックも含める。
            blocks = List[tuple[u64, int]](num_blocks)
            z = 0
            for block in range(num_blocks):
                start = z
                bits = u64(0)
                base = block << 6
                for i in range(base, min(base + 64, n)):
                    x = a[i]
                    zero = 1 ^ ((x >> shift) & 1)
                    bits |= u64(zero) << u64(i - base)
                    # 両側の末尾に仮置きし、採用する側の添字だけ進める。
                    a[z] = x
                    ones[i - z] = x
                    z += zero
                blocks.append((bits, start))
            self.levels.append(_WaveletLevel(1 << shift, z, blocks))
            if shift and z < n:
                str.memcpy(
                    (a.arr.ptr + z).as_byte(),
                    ones.ptr.as_byte(),
                    (n - z) * 8,
                )

    def kth_smallest(s, l, r, k):
        """小さい方から k 番目の値を返す。k は 0 始まり。"""
        assert 0 <= l <= r <= s.n and 0 <= k < r - l
        x = 0
        for level in s.levels:
            a, b = level.rank0(l, r)
            if k < b - a:
                l, r = a, b
            else:
                k -= b - a
                x |= level.bit
                l, r = level.mid + l - a, level.mid + r - b
        return s.values[x]

    def kth_largest(s, l, r, k):
        """大きい方から k 番目の値を返す。k は 0 始まり。"""
        return s.kth_smallest(l, r, r - l - 1 - k)

    def _lower_bound(s, x):
        if isinstance(s.values, list[int]) and isinstance(x, int):
            if len(s.rank) == 0 and s.values:
                if x <= s.values[0]:
                    return 0
                if x > s.values[-1]:
                    return len(s.values)
                return x - s.values[0]
        return bisect_left(s.values, x)

    def count(s, l, r, x):
        """x の出現回数を返す。"""
        assert 0 <= l <= r <= s.n
        if len(s.rank):
            i = s.rank.get(x, -1)
            if i < 0:
                return 0
        else:
            i = s._lower_bound(x)
            if i == len(s.values) or s.values[i] != x:
                return 0
        for level in s.levels:
            if l == r:
                break
            a, b = level.rank0(l, r)
            if i & level.bit:
                l, r = level.mid + l - a, level.mid + r - b
            else:
                l, r = a, b
        return r - l

    def count_lt(s, l, r, x):
        """x 未満の要素数を返す。"""
        assert 0 <= l <= r <= s.n
        i = s._lower_bound(x)
        if i <= 0:
            return 0
        if i >= len(s.values):
            return r - l
        less = 0
        for level in s.levels:
            if l == r:
                break
            a, b = level.rank0(l, r)
            if i & level.bit:
                # 0 側はすべて x 未満。1 側だけを次の段で調べる。
                less += b - a
                l, r = level.mid + l - a, level.mid + r - b
            else:
                l, r = a, b
        return less

    def range_freq(s, l, r, lower, upper):
        """lower 以上 upper 未満の要素数を返す。"""
        if lower >= upper:
            return 0
        return s.count_lt(l, r, upper) - s.count_lt(l, r, lower)

    def prev_value(s, l, r, x):
        """x 未満の最大値を返す。存在しなければ None。"""
        k = s.count_lt(l, r, x)
        return s.kth_smallest(l, r, k - 1) if k else None

    def next_value(s, l, r, x):
        """x 以上の最小値を返す。存在しなければ None。"""
        k = s.count_lt(l, r, x)
        return s.kth_smallest(l, r, k) if k < r - l else None
