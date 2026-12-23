from algorithm_library.python.data_structure.BIT import BIT


class EulerTour:
    # 任意の頂点番号・根・辺重み。頂点は 0..N-1 または 1..N。
    def __init__(s, N):
        s.N = N
        s.G = [[] for _ in range(N + 1)]
        s._in = [-1] * (N + 1)
        s._out = [-1] * (N + 1)
        s.m = 0
        s.vs, s.ws, s.es, s.depth = [], [], [], []

    def add_edge(s, u, v, w):
        s.m += 1
        s.G[u].append((v, w, s.m))
        s.G[v].append((u, w, s.m))

    def _build_fentree(s):
        s.fen = BIT(s.ws[:])

    def _build_lca(s):
        # 行きがけ順で u<v なら、区間 (u,v] の親の最小順位が LCA。
        # 行きがけの直前に訪れた頂点が親なので、巡回列を順に読むだけでよい。
        order = s.order = [s.root]
        rank = s.rank = [0] * (s.N + 1)
        a = s.parent_rank = []
        for i in range(1, len(s.vs)):
            if s.es[i] > 0:
                v = s.vs[i]
                rank[v] = len(order)
                order.append(v)
                a.append(rank[abs(s.vs[i - 1])])
        n = len(a)
        # 16 要素ずつ、左右の端からの累積最小値を保存する。
        pre, suf = a[:], a[:]
        s.prefix_min, s.suffix_min = pre, suf
        blocks = []
        for base in range(0, n, 16):
            end = min(base + 16, n)
            for i in range(base + 1, end):
                if pre[i - 1] < pre[i]:
                    pre[i] = pre[i - 1]
            for i in range(end - 2, base - 1, -1):
                if suf[i + 1] < suf[i]:
                    suf[i] = suf[i + 1]
            blocks.append(suf[base])

        # Sparse Table にはブロックごとの最小値だけを載せる。
        tab = s.lca_tab = [blocks]
        for k in range(len(blocks).bit_length() - 1):
            prev = tab[-1]
            row = prev[1 << k :]
            for i in range(len(row)):
                if prev[i] < row[i]:
                    row[i] = prev[i]
            tab.append(row)

    # vs/ws/es/depth と _in/_out（終了位置を含む）を構築
    def build(s, root, *, lca=True, path_sum=True):
        s.root = root
        s.fen = s.lca_tab = None
        s._in[:] = s._out[:] = [-1] * (s.N + 1)
        tin, tout = s._in, s._out
        n = sum(map(len, s.G)) + 1
        s.vs, s.ws, s.es, s.depth = ([0] * n for _ in range(4))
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
        if s.fen is None:
            s._build_fentree()
        return s.fen.prod0(s._in[u] + 1)

    def lca(s, u, v):
        if s._in[u] > s._in[v]:
            u, v = v, u
        if s._in[v] <= s._out[u]:
            return u
        if s.lca_tab is None:
            s._build_lca()
        l, r = s.rank[u], s.rank[v] - 1
        a, b = l >> 4, r >> 4
        if a == b:
            # 単一のブロック内なら最大 16 要素。
            best = s.parent_rank[l]
            for i in range(l + 1, r + 1):
                if s.parent_rank[i] < best:
                    best = s.parent_rank[i]
        else:
            best = min(s.suffix_min[l], s.prefix_min[r])
        if a + 1 < b:
            k = (b - a - 1).bit_length() - 1
            row = s.lca_tab[k]
            best = min(best, row[a + 1], row[b - (1 << k)])
        return s.order[best]

    def get_distance(s, u, v):
        a = s.lca(u, v)
        return s.path_sum(u) + s.path_sum(v) - 2 * s.path_sum(a)
