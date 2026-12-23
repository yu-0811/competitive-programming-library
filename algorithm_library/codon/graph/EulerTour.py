def _euler_tour_bit_length(n: int) -> int:
    return 64 - n.__ctlz__()


class _EulerTourBIT:  # 1点加算区間和
    def __init__(self):
        self.d: list[int] = []
        self.n = 0

    def _build(s, a):
        d = s.d = a
        n = s.n = len(d)
        for i in range(n):
            j = i | (i + 1)
            if j < n:
                d[j] += d[i]

    def add(s, p, x):
        assert 0 <= p < s.n
        d = s.d
        while p < s.n:
            d[p] += x
            p |= p + 1

    def set(s, p, x):
        s.add(p, x - s.get(p))

    def get(s, p):
        return s.prod(p, p + 1)

    def prod0(s, r):
        res = 0
        while r:
            res += s.d[r - 1]
            r &= r - 1
        return res

    def prod(s, l, r):
        assert 0 <= l <= r <= s.n
        return s.prod0(r) - s.prod0(l)


class EulerTour:
    # 任意の頂点番号・根・辺重み。頂点は 0..N-1 または 1..N。
    def __init__(self, N):
        self.N = N
        # 木の平均次数は 2 未満。各隣接リストの初期容量を抑える。
        self.G = [List[tuple[int, int, int]](2) for _ in range(N + 1)]
        self._in = [-1] * (N + 1)
        self._out = [-1] * (N + 1)
        self.m = 0
        self.vs: list[int] = []
        self.ws: list[int] = []
        self.es: list[int] = []
        self.depth: list[int] = []
        self.root = 0
        self.fen = _EulerTourBIT()
        self.parent_rank: list[int] = []
        self.mask: list[int] = []
        self.lca_tab: list[list[int]] = []
        self.rank: list[int] = []
        self.order: list[int] = []
        self.has_fen = False
        self.has_lca = False

    def add_edge(s, u, v, w):
        s.m += 1
        s.G[u].append((v, w, s.m))
        s.G[v].append((u, w, s.m))

    def _build_fentree(s):
        s.fen._build(s.ws[:])
        s.has_fen = True

    def _build_lca(s):
        s.has_lca = True
        # 行きがけ順で u<v なら、区間 (u,v] の親の最小順位が LCA。
        # 行きがけの直前に訪れた頂点が親なので、巡回列を順に読むだけでよい。
        order = s.order = [s.root]
        rank = s.rank = [0] * (s.N + 1)
        a = s.parent_rank = List[int](s.N)
        for i in range(1, len(s.vs)):
            if s.es[i] > 0:
                v = s.vs[i]
                rank[v] = len(order)
                order.append(v)
                a.append(rank[abs(s.vs[i - 1])])
        n = len(a)
        # 64 要素ずつ、最小値の候補を単調スタックに積み、添字をビット集合で残す。
        masks = s.mask = [0] * n
        blocks = []
        for base in range(0, n, 64):
            mask = 0
            for i in range(base, min(base + 64, n)):
                while mask:
                    j = 63 - mask.__ctlz__()
                    if a[base + j] < a[i]:
                        break
                    mask ^= 1 << j
                mask |= 1 << (i - base)
                masks[i] = mask
            blocks.append(a[base + mask.__cttz__()])

        # Sparse Table にはブロックごとの最小値だけを載せる。
        tab = s.lca_tab = [blocks]
        for k in range(_euler_tour_bit_length(len(blocks)) - 1):
            prev = tab[-1]
            row = prev[1 << k :]
            for i in range(len(row)):
                if prev[i] < row[i]:
                    row[i] = prev[i]
            tab.append(row)

    # vs/ws/es/depth と _in/_out（終了位置を含む）を構築
    def build(s, root, lca=True, path_sum=True):
        s.root = root
        s.has_fen = s.has_lca = False
        s._in = [-1] * (s.N + 1)
        s._out = [-1] * (s.N + 1)
        tin, tout = s._in, s._out
        n = sum(map(len, s.G)) + 1
        s.vs, s.ws, s.es, s.depth = [0] * n, [0] * n, [0] * n, [0] * n
        vs, ws, es, depth = s.vs, s.ws, s.es, s.depth
        parent = [-1] * (s.N + 1)
        stack = [root]
        t, d = 0, -1
        while stack:
            v = stack.pop()
            if v >= 0:
                tin[v] = tout[v] = t
                vs[t] = v
                d += 1
                for u, w, i in s.G[v]:
                    if u == parent[v]:
                        ws[t], es[t] = w, i
                    else:
                        parent[u] = v
                        stack.append(~u)
                        stack.append(u)
            else:
                child = ~v
                v = parent[child]
                tout[v] = t
                vs[t] = -v
                ws[t], es[t] = -ws[tin[child]], -es[tin[child]]
                d -= 1
            depth[t] = d
            t += 1
        for a in (vs, ws, es, depth):
            del a[t:]
        if path_sum:
            s._build_fentree()
        if lca:
            s._build_lca()

    def path_sum(s, u):
        if not s.has_fen:
            s._build_fentree()
        return s.fen.prod0(s._in[u] + 1)

    def lca(s, u, v):
        if s._in[u] > s._in[v]:
            u, v = v, u
        if s._in[v] <= s._out[u]:
            return u
        if not s.has_lca:
            s._build_lca()
        l, r = s.rank[u], s.rank[v] - 1
        # 両端のブロックは区間内に残る候補のうち、最下位ビットが最小値の位置。
        a, b = l >> 6, r >> 6
        end = min(r, (a << 6) + 63)
        candidates = s.mask[end] & (-1 << (l & 63))
        best = s.parent_rank[(a << 6) + candidates.__cttz__()]
        if a < b:
            best = min(best, s.parent_rank[(b << 6) + s.mask[r].__cttz__()])
        if a + 1 < b:
            k = _euler_tour_bit_length(b - a - 1) - 1
            row = s.lca_tab[k]
            best = min(best, row[a + 1], row[b - (1 << k)])
        return s.order[best]

    def get_distance(s, u, v):
        a = s.lca(u, v)
        return s.path_sum(u) + s.path_sum(v) - 2 * s.path_sum(a)
