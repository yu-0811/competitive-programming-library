from heapq import heapify, heappop, heappush


class PackedTupleHeap:
    # 値は list[int]。bits は第2成分以降のビット幅。
    # 後続成分は非負で各ビット幅内に収め、総ビット幅は 64 以下にする。
    def __init__(self, bits: list[int], values: list[list[int]] = []):
        self.bits = bits
        self.q = [self._pack(x) for x in values]
        heapify(self.q)

    def __len__(s):
        return len(s.q)

    def __bool__(s):
        return bool(s.q)

    def _pack(s, x: list[int]) -> Int[128]:
        v = Int[128](x[0])
        for a, b in zip(x[1:], s.bits):
            v = (v << Int[128](b)) | Int[128](a)
        return v

    def _unpack(s, v: Int[128]) -> list[int]:
        x = []
        for b in reversed(s.bits):
            bits = Int[128](b)
            x.append(int(v & ((Int[128](1) << bits) - Int[128](1))))
            v >>= bits
        x.append(int(v))
        x.reverse()
        return x

    def top(s):
        return s._unpack(s.q[0])

    def push(s, x):
        heappush(s.q, s._pack(x))

    def pop(s):
        return s._unpack(heappop(s.q))
