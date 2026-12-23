from bisect import bisect_left


class _WaveletLevel:
    def __init__(s, bit, blocks):
        s.bit = bit
        s.blocks = blocks
        # 下位 16 ビットは 0 側に進む位置、上位はブロックの手前までの 0 の個数。
        total = 0
        for i, block in enumerate(blocks):
            blocks[i] = (total << 16) | block
            total += block.bit_count()
        s.mid = total

    def rank0(s, l, r):
        # [0, l), [0, r) の 0 の個数をまとめて求める。
        u, v = s.blocks[l >> 4], s.blocks[r >> 4]
        a = (u >> 16) + (u & ((1 << (l & 15)) - 1)).bit_count()
        b = (v >> 16) + (v & ((1 << (r & 15)) - 1)).bit_count()
        return a, b


class WaveletMatrix:
    """静的な配列の半開区間 [l, r) に対する順位・個数クエリ。

    値の種類数を σ として、構築 O(n log(σ+1))、
    各クエリ O(log(σ+1))。値は比較・ハッシュ可能なものに限る。
    """

    def __init__(s, data):
        s.n = n = len(data)
        unique = set(data)
        # 整数の値域が狭ければ最小値を引くだけで、座標圧縮に比べて高々 1 段増える。
        if n and all(type(x) is int for x in data):
            lo, hi = min(unique), max(unique)
        else:
            lo = hi = None
        if lo is not None and hi - lo < 2 * len(unique):
            s.rank = None
            s.values = range(lo, hi + 1)
            a = [x - lo for x in data]
        else:
            s.values = sorted(unique)
            s.rank = rank = {x: i for i, x in enumerate(s.values)}
            a = [rank[x] for x in data]
        del unique
        s.levels = []
        ones = [0] * n
        for shift in reversed(range(max(0, len(s.values) - 1).bit_length())):
            # r = n でもブロックを参照できるようにする。
            blocks = [0] * ((n >> 4) + 1)
            z = 0
            for i, x in enumerate(a):
                zero = 1 - ((x >> shift) & 1)
                blocks[i >> 4] |= zero << (i & 15)
                # 両側の空き位置に書き、該当する側の要素数だけを増やす。
                # z <= i なので a の未処理部分は上書きしない。
                a[z] = ones[i - z] = x
                z += zero
            s.levels.append(_WaveletLevel(1 << shift, blocks))
            if shift:
                a[z:] = ones[: n - z]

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
        if s.rank is None and type(x) is int:
            return x - s.values.start
        return bisect_left(s.values, x)

    def count(s, l, r, x):
        """x の出現回数を返す。"""
        assert 0 <= l <= r <= s.n
        if s.rank is None:
            i = s._lower_bound(x)
            if not 0 <= i < len(s.values) or s.values[i] != x:
                return 0
        else:
            i = s.rank.get(x)
            if i is None:
                return 0
        for level in s.levels:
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
