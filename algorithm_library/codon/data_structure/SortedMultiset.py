# 参考: https://github.com/tatyam-prime/SortedSet/blob/main/SortedMultiset.py
from math import ceil as _sortedmultiset_ceil, sqrt as _sortedmultiset_sqrt
from bisect import bisect_left, bisect_right
import internal.gc as _sortedmultiset_gc


def _sortedmultiset_insert(a: list[T], idx: int, x: T, T: type):
    n = a.len
    if n == a.arr.len:
        a._resize_if_full()
    if idx < n:
        str.memmove(
            (a.arr.ptr + idx + 1).as_byte(),
            (a.arr.ptr + idx).as_byte(),
            (n - idx) * _sortedmultiset_gc.sizeof(T),
        )
    a.arr.ptr[idx] = x
    a.len = n + 1


def _sortedmultiset_pop(a: list[T], idx: int, T: type) -> T:
    n = a.len
    x = a.arr.ptr[idx]
    if idx + 1 < n:
        str.memmove(
            (a.arr.ptr + idx).as_byte(),
            (a.arr.ptr + idx + 1).as_byte(),
            (n - idx - 1) * _sortedmultiset_gc.sizeof(T),
        )
    a.len = n - 1
    return x


class SortedMultiset:

    def __init__(self, a: list[int] = []):
        "ソート済みなら O(N)、それ以外は O(N log N)"
        a = sorted(a)
        n = self.size = len(a)
        k = _sortedmultiset_ceil(_sortedmultiset_sqrt(n))
        self.a = [a[n * i // k : n * (i + 1) // k] for i in range(k)]

        # バケットを探すときは最大値をまとめた配列だけを二分探索する。
        self.maxima = [bucket[-1] for bucket in self.a]
        # 順位が必要になった時だけバケット長の Fenwick Tree を作る。
        self.bit: list[int] = []

    def _sizes(s):
        if not s.bit:
            tree = s.bit = [len(a) for a in s.a]
            for i in range(len(tree)):
                j = i | (i + 1)
                if j < len(tree):
                    tree[j] += tree[i]
        return s.bit

    def _update_size(s, b, delta):
        while b < len(s.bit):
            s.bit[b] += delta
            b |= b + 1

    def __iter__(s):
        for a in s.a: yield from a

    def _position(s, x, right=False):
        "挿入先のバケット、バケット番号、挿入位置を返す。right=True なら同値の末尾。"
        b = bisect_right(s.maxima, x) if right else bisect_left(s.maxima, x)
        if b == len(s.a):
            b -= 1
            return s.a[b], b, len(s.a[b])
        a = s.a[b]
        return a, b, bisect_right(a, x) if right else bisect_left(a, x)

    def __contains__(s, x):
        if s.size == 0: return False
        a, _, i = s._position(x)
        return i != len(a) and a[i] == x

    def count(s, x):
        "x の出現回数を返す。"
        return s.index_right(x) - s.index(x)

    def add(s, x):
        "x を 1 個追加する。 / O(√N)"
        if s.size == 0:
            s.a = [[x]]
            s.maxima = [x]
            s.size = 1
            return
        a, b, i = s._position(x)
        _sortedmultiset_insert(a, i, x)
        s.size += 1
        if len(a) > 2 * len(s.a):
            mid = len(a) >> 1
            right = a[mid:]
            a.len = mid
            _sortedmultiset_insert(s.a, b + 1, right)
            s.maxima[b] = a[-1]
            _sortedmultiset_insert(s.maxima, b + 1, right[-1])
            s.bit.clear()
        else:
            if i == len(a) - 1:
                s.maxima[b] = x
            s._update_size(b, 1)

    def _pop(s, a, b, i):
        ans = _sortedmultiset_pop(a, i)
        s.size -= 1
        if not a:
            _sortedmultiset_pop(s.a, b)
            _sortedmultiset_pop(s.maxima, b)
            s.bit.clear()
        else:
            if i == len(a):
                s.maxima[b] = a[-1]
            s._update_size(b, -1)
        return ans

    def discard(s, x):
        "x を 1 個削除し、削除できたら True を返す。 / O(√N)"
        if s.size == 0: return False
        a, b, i = s._position(x)
        if i == len(a) or a[i] != x: return False
        s._pop(a, b, i)
        return True

    def lt(s, x: int) -> Optional[int]:
        "x 未満の最大の要素を返す。存在しなければ None を返す。"
        if not s.size or s.a[0][0] >= x:
            return None
        a, b, i = s._position(x)
        return a[i - 1] if i else s.a[b - 1][-1]

    def le(s, x: int) -> Optional[int]:
        "x 以下の最大の要素を返す。存在しなければ None を返す。"
        if not s.size or s.a[0][0] > x:
            return None
        a, b, i = s._position(x, True)
        return a[i - 1] if i else s.a[b - 1][-1]

    def gt(s, x: int) -> Optional[int]:
        "x より大きい最小の要素を返す。存在しなければ None を返す。"
        if not s.size or s.a[-1][-1] <= x:
            return None
        a, _, i = s._position(x, True)
        return a[i]

    def ge(s, x: int) -> Optional[int]:
        "x 以上の最小の要素を返す。存在しなければ None を返す。"
        if not s.size or s.a[-1][-1] < x:
            return None
        a, _, i = s._position(x)
        return a[i]

    def _locate(s, i):
        if i < 0:
            i += s.size
        if not 0 <= i < s.size:
            raise IndexError()
        if i < len(s.a[0]):
            return 0, i
        if i >= s.size - len(s.a[-1]):
            return len(s.a) - 1, i - s.size + len(s.a[-1])
        # 先頭から何バケット飛ばせるかを上位ビットから決める。
        tree = s._sizes()
        b = 0
        step = 1 << (63 - len(tree).__ctlz__())
        while step:
            j = b + step
            if j <= len(tree) and tree[j - 1] <= i:
                i -= tree[j - 1]
                b = j
            step >>= 1
        return b, i

    def __getitem__(s, i):
        "i 番目の要素を返す。"
        b, j = s._locate(i)
        return s.a[b][j]

    def pop(s, i=-1):
        "i 番目の要素を削除して返す。"
        b, j = s._locate(i)
        return s._pop(s.a[b], b, j)

    def _index(s, x, right):
        if not s.size:
            return 0
        _, b, ans = s._position(x, right)
        tree = s._sizes()
        while b:
            ans += tree[b - 1]
            b &= b - 1
        return ans

    def index(s, x):
        "x 未満の要素数を返す。"
        return s._index(x, False)

    def index_right(s, x):
        "x 以下の要素数を返す。"
        return s._index(x, True)

    def __len__(s):
        return s.size

    def __str__(s):
        return "{" + str(list(s))[1:-1] + "}"
