# 0 <= u, v < n。始点ごとの辺は入力順を保つ。
def csr(n: int, edges):
    start = [0] * (n + 1)
    for u, _ in edges:
        start[u + 1] += 1
    for u in range(n):
        start[u + 1] += start[u]
    cursor = start[:]
    to = [0] * len(edges)
    for u, v in edges:
        to[cursor[u]] = v
        cursor[u] += 1
    return start, to


class Graph:
    # m 本の辺を追加した後、隣接先とコストの組を get_edges で取得できる。
    def __init__(self, n: int, m: int):
        self.n = n
        self.start = [0] * (n + 1)
        self.buf: list[tuple[int, int, int]] = []
        self.endList = [(0, 0)] * m

    def add_edge(s, u: int, v: int, cost: int = 1):
        s.buf.append((u, v, cost))
        if len(s.buf) == len(s.endList):
            s.build()

    def build(s):
        start = [0] * (s.n + 1)
        for u, _, _ in s.buf:
            start[u + 1] += 1
        for u in range(s.n):
            start[u + 1] += start[u]
        s.start = start
        cursor = start[:]
        for u, v, cost in s.buf:
            s.endList[cursor[u]] = (v, cost)
            cursor[u] += 1

    def get_edges(s, u: int):
        return s.endList[s.start[u]:s.start[u + 1]]
