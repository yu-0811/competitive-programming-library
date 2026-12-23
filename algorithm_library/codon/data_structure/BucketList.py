# 任意の場所に挿入したり削除とかができる
from math import ceil as _bucketlist_ceil, sqrt as _bucketlist_sqrt
import internal.gc as _bucketlist_gc


def _bucketlist_insert(a: list[T], idx: int, x: T, T: type):
    n = a.len
    if n == a.arr.len:
        a._resize_if_full()
    if idx < n:
        str.memmove(
            (a.arr.ptr + idx + 1).as_byte(),
            (a.arr.ptr + idx).as_byte(),
            (n - idx) * _bucketlist_gc.sizeof(T),
        )
    a.arr.ptr[idx] = x
    a.len = n + 1


def _bucketlist_pop(a: list[T], idx: int, T: type) -> T:
    n = a.len
    x = a.arr.ptr[idx]
    if idx + 1 < n:
        str.memmove(
            (a.arr.ptr + idx).as_byte(),
            (a.arr.ptr + idx + 1).as_byte(),
            (n - idx - 1) * _bucketlist_gc.sizeof(T),
        )
    a.len = n - 1
    return x


class BucketList:

    def __init__(self, values: Optional[list[int]] = None):
        a = list[int]() if values is None else list(unwrap(values))
        n = self.size = len(a)
        k = _bucketlist_ceil(_bucketlist_sqrt(n / 16))
        self.a = [
            a[n * i // k : n * (i + 1) // k]
            for i in range(k)
        ]

    def __iter__(s):
        for a in s.a:
            yield from a

    def __contains__(s, x):
        "x が含まれていれば True を返す。 / O(N)"
        for y in s:
            if x == y:
                return True
        return False

    # i 番目の要素を含むバケット、バケット番号、その中での添字
    def _locate(s, i):
        if i < 0:
            for b in range(len(s.a) - 1, -1, -1):
                a = s.a[b]
                i += len(a)
                if i >= 0:
                    return a, b, i
        else:
            for b, a in enumerate(s.a):
                if i < len(a):
                    return a, b, i
                i -= len(a)
        raise IndexError()

    def insert(s, i, x):
        "i 番目の位置に x を挿入する。 / O(√N)"
        if i == s.size or (not s.size and i == -1):
            if not s.a:
                s.a.append(list[int]())
            b = len(s.a) - 1
            a = s.a[b]
            i = len(a)
        else:
            a, b, i = s._locate(i)
        _bucketlist_insert(a, i, x)
        s.size += 1
        if len(a) > len(s.a) * 24:
            mid = len(a) >> 1
            right = a[mid:]
            a.len = mid
            _bucketlist_insert(s.a, b + 1, right)

    def append(s, x):
        "末尾に x を追加する。 / 償却 O(1)"
        s.insert(s.size, x)

    def extend(s, a):
        for x in a:
            s.append(x)

    def __getitem__(s, i):
        a, _, i = s._locate(i)
        return a[i]

    def pop(s, i=-1):
        "i 番目の要素を削除して返す。 / O(√N) / i < 0 なら O(-i)"
        a, b, i = s._locate(i)
        ans = _bucketlist_pop(a, i)
        s.size -= 1
        if not a:
            _bucketlist_pop(s.a, b)
        return ans

    def count(s, x):
        "x の出現回数を返す。 / O(N)"
        return sum(1 for y in s if x == y)

    def index(s, x):
        "最初に現れる x の添字を返す。見つからなければ ValueError を送出する。 / O(N)"
        for i, y in enumerate(s):
            if x == y:
                return i
        raise ValueError()

    def remove(s, x):
        "最初に現れる x を削除する。見つからなければ ValueError を送出する。 / O(N)"
        s.pop(s.index(x))

    def clear(s):
        s.a = []
        s.size = 0

    def reverse(s):
        s.a.reverse()
        for a in s.a:
            a.reverse()

    def copy(s):
        return BucketList(list(s))

    def __len__(s):
        return s.size

    def __str__(s):
        return str(list(s))
