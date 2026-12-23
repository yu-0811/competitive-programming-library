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
        k = _sortedmultiset_ceil(_sortedmultiset_sqrt(n / 16))
        self.a = [a[n * i // k : n * (i + 1) // k] for i in range(k)]

    def __iter__(s):
        for a in s.a: yield from a

    def _position(s, x):
        "x を挿入するバケット、その添字、バケット内の挿入位置を返す。s は空でないこと。"
        l, r = 0, len(s.a) - 1
        while l < r:
            m = (l + r) // 2
            if x <= s.a[m][-1]:
                r = m
            else:
                l = m + 1
        a = s.a[l]
        return (a, l, bisect_left(a, x))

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
            s.size = 1
            return
        a, b, i = s._position(x)
        _sortedmultiset_insert(a, i, x)
        s.size += 1
        if len(a) > len(s.a) * 24:
            mid = len(a) >> 1
            right = a[mid:]
            a.len = mid
            _sortedmultiset_insert(s.a, b + 1, right)

    def _pop(s, a, b, i):
        ans = _sortedmultiset_pop(a, i)
        s.size -= 1
        if not a:
            _sortedmultiset_pop(s.a, b)
        return ans

    def discard(s, x):
        "x を 1 個削除し、削除できたら True を返す。 / O(√N)"
        if s.size == 0: return False
        a, b, i = s._position(x)
        if i == len(a) or a[i] != x: return False
        s._pop(a, b, i)
        return True

    # lt・gt・index_right は整数用。小数では le・ge・index を複製し、以下のコメントに従って変更する。
    def lt(s, x: int) -> Optional[int]:
        "x 未満の最大の要素を返す。存在しなければ None を返す。"
        if s.size == 0 or s.a[0][0] >= x:
            return None
        l, r = 0, len(s.a) - 1
        while l < r:
            m = (l + r + 1) >> 1
            if s.a[m][0] < x:
                l = m
            else:
                r = m - 1
        a = s.a[l]
        return a[bisect_left(a, x) - 1]

    def le(s, x: int) -> Optional[int]:
        "x 以下の最大の要素を返す。存在しなければ None を返す。"
        if s.size == 0 or s.a[0][0] > x:
            return None
        l, r = 0, len(s.a) - 1
        while l < r:
            m = (l + r + 1) >> 1
            if s.a[m][0] <= x:
                l = m
            else:
                r = m - 1
        a = s.a[l]
        return a[bisect_right(a, x) - 1]

    def gt(s, x: int) -> Optional[int]:
        "x より大きい最小の要素を返す。存在しなければ None を返す。"
        if s.size == 0 or s.a[-1][-1] <= x:
            return None
        l, r = 0, len(s.a) - 1
        while l < r:
            m = (l + r) >> 1
            if s.a[m][-1] > x:
                r = m
            else:
                l = m + 1
        a = s.a[l]
        return a[bisect_right(a, x)]

    def ge(s, x: int) -> Optional[int]:
        "x 以上の最小の要素を返す。存在しなければ None を返す。"
        if s.size == 0 or s.a[-1][-1] < x:
            return None
        l, r = 0, len(s.a) - 1
        while l < r:
            m = (l + r) >> 1
            if s.a[m][-1] >= x:
                r = m
            else:
                l = m + 1
        a = s.a[l]
        return a[bisect_left(a, x)]

    def __getitem__(s, i):
        "i 番目の要素を返す。"
        if i < 0:
            for b in range(len(s.a) - 1, -1, -1):
                a = s.a[b]
                i += len(a)
                if i >= 0: return a[i]
        else:
            for a in s.a:
                if i < len(a): return a[i]
                i -= len(a)
        raise IndexError()

    def pop(s, i=-1):
        "i 番目の要素を削除して返す。"
        if i < 0:
            for b in range(len(s.a) - 1, -1, -1):
                a = s.a[b]
                i += len(a)
                if i >= 0: return s._pop(a, b, i)
        else:
            for b, a in enumerate(s.a):
                if i < len(a): return s._pop(a, b, i)
                i -= len(a)
        raise IndexError()

    def index(s, x):
        "x 未満の要素数を返す。"
        ans = 0
        for a in s.a:
            if a[-1] >= x:  # index_right なら >
                return ans + bisect_left(a, x)  # index_right なら bisect_right
            ans += len(a)
        return ans

    def index_right(s, x):
        "x 以下の要素数を返す。"
        ans = 0
        for a in s.a:
            if a[-1] > x:
                return ans + bisect_right(a, x)
            ans += len(a)
        return ans

    def __len__(s):
        return s.size

    def __str__(s):
        return "{" + str(list(s))[1:-1] + "}"
