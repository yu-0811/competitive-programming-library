# 両端への追加は償却 O(1)、両端からの削除・添字での読み書きは O(1)。
# q = Deque([1, 2, 3])  # 最大要素数が分かる場合は Deque(capacity=Q) で事前確保
# q.appendleft(0); q.append(4); q[-1] = q[2]; q.popleft(); q.pop()
# 範囲外の添字と空の pop / popleft は IndexError。


class Deque:
    def __init__(s, values=(), capacity=0):
        a = list(values)
        s.size = len(a)
        s.head = 0
        n = 1 << (max(8, capacity, s.size) - 1).bit_length()
        s.mask = n - 1
        # 整数だけを入れる場合に PyPy が整数専用のリストを使えるよう空きは 0 にする。
        a.extend([0] * (n - s.size))
        s.a = a

    def __len__(s):
        return s.size

    def __iter__(s):
        a, head, mask = s.a, s.head, s.mask
        for i in range(s.size):
            yield a[(head + i) & mask]

    def _index(s, i):
        if i < 0:
            i += s.size
        if not 0 <= i < s.size:
            raise IndexError
        return (s.head + i) & s.mask

    def __getitem__(s, i):
        return s.a[s._index(i)]

    def __setitem__(s, i, x):
        s.a[s._index(i)] = x

    def _grow(s):
        # 満杯のときだけ、先頭から順に並べ直して容量を倍にする。
        a, h = s.a, s.head
        s.a = a[h:] + a[:h] + [0] * len(a)
        s.head = 0
        s.mask = len(s.a) - 1

    def append(s, x):
        if s.size == len(s.a):
            s._grow()
        s.a[(s.head + s.size) & s.mask] = x
        s.size += 1

    def appendleft(s, x):
        if s.size == len(s.a):
            s._grow()
        s.head = (s.head - 1) & s.mask
        s.a[s.head] = x
        s.size += 1

    def pop(s):
        if not s.size:
            raise IndexError
        s.size -= 1
        i = (s.head + s.size) & s.mask
        x = s.a[i]
        s.a[i] = 0
        return x

    def popleft(s):
        if not s.size:
            raise IndexError
        i = s.head
        x = s.a[i]
        s.a[i] = 0
        s.head = (i + 1) & s.mask
        s.size -= 1
        return x
