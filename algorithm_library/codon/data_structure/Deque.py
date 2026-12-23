# template.py の bit_length を使う。
# 両端への追加は償却 O(1)、両端からの削除・添字での読み書きは O(1)。
# q = Deque([1, 2, 3])  # 最大要素数が分かる場合は Deque(capacity=Q) で事前確保
# q.appendleft(0); q.append(4); q[-1] = q[2]; q.popleft(); q.pop()
# 範囲外の添字と空の pop / popleft は IndexError。


class Deque:
    def __init__(self, values: Optional[list[int]] = None, capacity: int = 0):
        a = list[int]() if values is None else list(unwrap(values))
        self.size = len(a)
        self.head = 0
        n = 1 << bit_length(max(8, capacity, self.size) - 1)
        self.mask = n - 1
        a.extend([0] * (n - self.size))
        self.a = a

    def __len__(s) -> int:
        return s.size

    def __iter__(s):
        a, head, mask = s.a, s.head, s.mask
        for i in range(s.size):
            yield a[(head + i) & mask]

    def _index(s, i: int) -> int:
        if i < 0:
            i += s.size
        if not (0 <= i < s.size):
            raise IndexError()
        return (s.head + i) & s.mask

    def __getitem__(s, i: int) -> int:
        return s.a[s._index(i)]

    def __setitem__(s, i: int, x: int):
        s.a[s._index(i)] = x

    def _grow(s):
        # 満杯のときだけ、先頭から順に並べ直して容量を倍にする。
        a, h = s.a, s.head
        s.a = a[h:] + a[:h] + [0] * len(a)
        s.head = 0
        s.mask = len(s.a) - 1

    def append(s, x: int):
        if s.size == len(s.a):
            s._grow()
        s.a[(s.head + s.size) & s.mask] = x
        s.size += 1

    def appendleft(s, x: int):
        if s.size == len(s.a):
            s._grow()
        s.head = (s.head - 1) & s.mask
        s.a[s.head] = x
        s.size += 1

    def pop(s) -> int:
        if not s.size:
            raise IndexError()
        s.size -= 1
        i = (s.head + s.size) & s.mask
        x = s.a[i]
        s.a[i] = 0
        return x

    def popleft(s) -> int:
        if not s.size:
            raise IndexError()
        i = s.head
        x = s.a[i]
        s.a[i] = 0
        s.head = (i + 1) & s.mask
        s.size -= 1
        return x
