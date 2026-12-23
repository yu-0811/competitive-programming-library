# template.py の bit_length を使う。
from bisect import bisect_left, bisect_right


# 静的な配列 A の区間 [l, r) に、値 x が何回出現するかを答える関数 count を返す
# count = range_frequency(data) で前処理（期待 O(n)）。
# count(l, r, x) は半開区間 [l, r) 内の x の個数を返す。
def range_frequency(data):
    # 出現位置を値ごとにまとめて一つの配列に格納する。
    ids = {}
    groups = [ids.setdefault(x, len(ids)) for x in data]
    start = [0] * (len(ids) + 1)
    for g in groups:
        start[g] += 1
    for g in range(len(ids)):
        start[g + 1] += start[g]
    pos = [0] * len(groups)
    for i in range(len(groups) - 1, -1, -1):
        g = groups[i]
        start[g] -= 1
        pos[start[g]] = i

    def count(l, r, x):
        g = ids.get(x, -1)
        if g < 0 or l >= r:
            return 0
        lo, hi = start[g], start[g + 1]
        a = bisect_left(pos, l, lo, hi)
        return bisect_left(pos, r, a, hi) - a

    return count


@tuple
class _MergeLevel:
    width: int
    blocks: list[tuple[u64, int]]

    def rank(s, i):
        bits, base = s.blocks[i >> 6]
        return base + (bits & ((u64(1) << u64(i & 63)) - u64(1))).popcnt()


class MergeSortTree:
    """構築 O(n log n)、区間内の個数クエリ O(log n)。"""
    def __init__(self, data):
        self.n = n = len(data)
        self.size = 1 << bit_length(max(0, n - 1))
        self.levels: list[_MergeLevel] = []
        src, dst = data[:], data[:]
        width = 1
        while width < self.size:
            # 各段で全ノードを連続してマージする。左の子から取った箇所だけ
            # ビットを立てれば、ソート済みの列を残すのは根だけでよい。
            bits = [u64(0)] * ((n >> 6) + 1)
            for base in range(0, n, width * 2):
                mid = min(base + width, n)
                end = min(base + 2 * width, n)
                a, b = base, mid
                for i in range(base, end):
                    if b == end or (a < mid and not src[b] < src[a]):
                        dst[i] = src[a]
                        bits[i >> 6] |= u64(1) << u64(i & 63)
                        a += 1
                    else:
                        dst[i] = src[b]
                        b += 1
            blocks = List[tuple[u64, int]](len(bits))
            total = 0
            for word in bits:
                blocks.append((word, total))
                total += word.popcnt()
            self.levels.append(_MergeLevel(width, blocks))
            src, dst = dst, src
            width <<= 1
        self.levels.reverse()
        self.values = src

    def _prefix(s, pos, lo, hi):
        # 根の [lo, hi) のうち、元の添字が pos 未満の要素を数える。
        if pos >= s.n:
            return hi - lo
        if hi - lo == s.n:
            return pos
        base = count = 0
        for level in s.levels:
            if pos == base or lo == hi:
                break
            # base より前のノードはすべて完全で、半数が左の子に属する。
            a = level.rank(base + lo) - (base >> 1)
            b = level.rank(base + hi) - (base >> 1)
            if pos & level.width:
                count += b - a
                lo -= a
                hi -= b
                base += level.width
            else:
                lo, hi = a, b
        return count

    # 区間 [l, r) で値が x 以下の要素数を求める
    def query_leq(s, l, r, x):
        if l >= r:
            return 0
        hi = bisect_right(s.values, x)
        return s._prefix(r, 0, hi) - s._prefix(l, 0, hi)

    # 区間 [l, r) で値が a 以上 b 未満の要素数を求める
    def query_range(s, l, r, a, b):
        if l >= r:
            return 0
        lo = bisect_left(s.values, a)
        if lo == s.n or not s.values[lo] < b:
            return 0
        hi = bisect_left(s.values, b, lo + 1)
        return s._prefix(r, lo, hi) - s._prefix(l, lo, hi)
