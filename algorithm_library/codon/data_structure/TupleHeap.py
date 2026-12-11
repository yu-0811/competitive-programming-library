# key(x) だけを比較する最小ヒープ。
# h = TupleHeap(lambda x: x[0], [(0, start)])  # (距離, 頂点) を距離だけで比較
# h.push((d, v)); d, v = h.pop(); h.top(); len(h)
# while h: d, v = h.pop()
# 先頭2成分で比較するなら key=lambda x: (x[0], x[1])。
# 後続成分は比較しない。同じキーの取り出し順は不定。空の pop/top は IndexError。


class TupleHeap:
    def __init__(self, key, values):
        self.key = key
        self.q = list(values)
        self.keys = [key(x) for x in self.q]
        for i in range(len(self.q) // 2 - 1, -1, -1):
            self._down(i)

    def __len__(s):
        return len(s.q)

    def __bool__(s):
        return bool(s.q)

    def top(s):
        return s.q[0]

    def push(s, x):
        a, q = s.keys, s.q
        key = s.key(x)
        i = len(q)
        a.append(key)
        q.append(x)
        while i:
            p = (i - 1) // 2
            if not key < a[p]:
                break
            a[i], q[i] = a[p], q[p]
            i = p
        a[i], q[i] = key, x

    def _down(s, i):
        a, q = s.keys, s.q
        n = len(q)
        key, x = a[i], q[i]
        while 2 * i + 1 < n:
            j = 2 * i + 1
            if j + 1 < n and a[j + 1] < a[j]:
                j += 1
            if not a[j] < key:
                break
            a[i], q[i] = a[j], q[j]
            i = j
        a[i], q[i] = key, x

    def pop(s):
        a, q = s.keys, s.q
        result = q[0]
        key, x = a.pop(), q.pop()
        if q:
            a[0], q[0] = key, x
            s._down(0)
        return result
