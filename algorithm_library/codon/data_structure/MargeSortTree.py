# template.py の bit_length を使う。
from bisect import bisect_left, bisect_right
from collections import defaultdict


# 静的な配列 A の区間 [l, r) に、値 x が何回出現するかを答える関数 count を返す
# count = range_frequency(data) で前処理（期待 O(n)）。
# count(l, r, x) は半開区間 [l, r) 内の x の個数を返す。
def range_frequency(data):
    pos = defaultdict(list[int])
    for i, x in enumerate(data):
        pos[x].append(i)
    empty: list[int] = []

    def count(l, r, x):
        indices = pos.get(x, empty)
        if not indices:
            return 0
        return bisect_left(indices, r) - bisect_left(indices, l)

    return count


class MergeSortTree:
    """構築 O(n log n)、区間内の個数クエリ O(log n)。"""
    def __init__(self, data):
        self.n = len(data)
        self.size = size = 1 << bit_length(max(0, self.n - 1))
        self.tree = tree = [data[:0] for _ in range(2 * size)]
        self.link = links = [list[int]() for _ in range(size)]

        for i, x in enumerate(data):
            tree[size + i] = [x]
        # 子ノードのソート済み列を線形マージしつつ、左の子への遷移表を同時に作る。
        for i in range(size - 1, 0, -1):
            left = tree[2 * i]
            right = tree[2 * i + 1]
            ln, rn = len(left), len(right)
            tot = ln + rn
            values = List(Array(tot), tot)
            prefix = List(Array[int](tot + 1), tot + 1)
            prefix[0] = 0
            a = b = k = 0
            while a < ln and b < rn:
                if not right[b] < left[a]:
                    values[k] = left[a]
                    a += 1
                else:
                    values[k] = right[b]
                    b += 1
                k += 1
                prefix[k] = a
            while a < ln:
                values[k] = left[a]
                a += 1
                k += 1
                prefix[k] = a
            while b < rn:
                values[k] = right[b]
                b += 1
                k += 1
                prefix[k] = a
            tree[i] = values
            links[i] = prefix

    def _count(s, l, r, lo, hi, node, height):
        links = s.link
        width = 1 << height
        mask = width - 1
        # 両端の累積個数を同じループで求め、その差を取る。
        res = hi - lo if r & mask == 0 else 0
        for pos, sign in ((l & mask, -1), (r & mask, 1)):
            v, a, b, bit = node, lo, hi, width
            count = 0
            while pos and a != b:
                bit >>= 1
                link = links[v]
                x, y = link[a], link[b]
                v <<= 1
                if pos & bit:
                    count += y - x
                    a -= x
                    b -= y
                    v += 1
                    pos -= bit
                else:
                    a, b = x, y
            res += sign * count
        return res

    # 区間 [l, r) で値が x 以下の要素数を求める
    def query_leq(s, l, r, x):
        if l >= r:
            return 0
        # 両端の葉を含む最小ノードでだけ二分探索する。
        height = bit_length(l ^ (r - 1))
        node = (l + s.size) >> height
        values = s.tree[node]
        hi = bisect_right(values, x)
        if hi == len(values):
            return r - l
        return s._count(l, r, 0, hi, node, height)

    # 区間[l, r) で値が a 以上 b 未満の要素数を求める
    def query_range(s, l, r, a, b):
        if l >= r:
            return 0
        height = bit_length(l ^ (r - 1))
        node = (l + s.size) >> height
        values = s.tree[node]
        lo = bisect_left(values, a)
        hi = bisect_left(values, b)
        if not lo and hi == len(values):
            return r - l
        return s._count(l, r, lo, hi, node, height)
