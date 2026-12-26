# HLD。参考: https://judge.yosupo.jp/submission/400748
class LCA:
    # n: 頂点数、E: 辺集合, r: 木の根
    def __init__(self, n, E, r=0):
        par = self.par = [0] * (n + 1)
        dep = self.dep = [-1] * (n + 1)
        siz = self.siz = [1] * (n + 1)
        jmp = self.jmp = [-1] * (n + 1)
        tin = self.tin = [0] * (n + 1)
        deg = [0] * (n + 1)

        for u, v in E:
            deg[u] += 1
            deg[v] += 1
            par[u] ^= v
            par[v] ^= u
        que = []
        for u in range(n + 1):
            if deg[u] == 1 and u != r:
                que.append(u)
            elif deg[u] == 0:
                par[u] = -1
        # Codon でも探索中に que へ追加した頂点を処理できるよう添字で読む。
        i = 0
        while i < len(que):
            u = que[i]
            i += 1
            v = par[u]
            siz[v] += siz[u]
            if siz[u] > tin[v]:
                tin[v] = siz[u]
                jmp[v] = u
            par[v] ^= u
            deg[v] -= 1
            if deg[v] == 1 and v != r:
                que.append(v)
        par[r] = -1

        if jmp[r] >= 0:
            siz[jmp[r]] = -siz[jmp[r]]
        jmp[r] = -1
        siz[r] = tin[r] + 1
        dep[r] = tin[r] = 0
        # 次数の配列を再利用。order[tin[u]] = u、jmp[u] は重いパスの先頭の親。
        deg.pop()
        order = self.order = deg
        order[0] = r
        for u in reversed(que):
            v = par[u]
            dep[u] = dep[v] + 1
            h, b = jmp[u], tin[u] + 1
            if h >= 0:
                siz[h] = -siz[h]
            if siz[u] < 0:
                tin[u] = tin[v] + 1
                jmp[u] = jmp[v]
            else:
                tin[u] = tin[v] + siz[v]
                siz[v] += siz[u]
                jmp[u] = v
            siz[u] = b
            order[tin[u]] = u

    # u と v の LCA を返す O(log N)
    def lca(self, u, v):
        tin, jmp = self.tin, self.jmp
        l, r = tin[u], tin[v]
        if l > r:
            l, r = r, l
            u, v = v, u
        if r < l + self.siz[u]:
            return u
        v = jmp[v]
        while l < tin[v]:
            v = jmp[v]
        return v

    # v から k 辺上の祖先。k = 0 なら v、範囲外なら -1。O(log N)
    def kth_ancestor(self, v, k):
        dep, jmp = self.dep, self.jmp
        if k < 0 or k > dep[v]:
            return -1
        target = dep[v] - k
        while jmp[v] >= 0 and dep[jmp[v]] >= target:
            v = jmp[v]
        # 同じ重いパスの中では深さの差と tin の差が一致する。
        return self.order[self.tin[v] - (dep[v] - target)]

    # u から v に向かって k 辺進んだ頂点。範囲外なら -1。O(log N)
    def jump(self, u, v, k):
        dep = self.dep
        a = self.lca(u, v)
        up = dep[u] - dep[a]
        if k <= up:
            return self.kth_ancestor(u, k)
        return self.kth_ancestor(v, up + dep[v] - dep[a] - k)

    # v 自身を含む部分木の order 上の半開区間 [l, r)。O(1)
    def subtree_range(self, v):
        l = self.tin[v]
        return l, l + self.siz[v]

    # 両端を含む u → v の頂点列を order 上の半開区間 [l, r) に分解。O(log N)
    # directed=True では逆向きの区間だけ (r, l) で返し、r-1 から l まで読む。
    def path_segments(self, u, v, directed=False):
        tin, dep, jmp = self.tin, self.dep, self.jmp
        d = dep[self.lca(u, v)]
        left: list[tuple[int, int]] = []
        right: list[tuple[int, int]] = []
        # LCA を含む重いパスまで両端から登る。
        while jmp[u] >= 0 and dep[jmp[u]] >= d:
            p = jmp[u]
            r = tin[u] + 1
            l = r - (dep[u] - dep[p])
            left.append((r, l) if directed else (l, r))
            u = p
        while jmp[v] >= 0 and dep[jmp[v]] >= d:
            p = jmp[v]
            r = tin[v] + 1
            right.append((r - (dep[v] - dep[p]), r))
            v = p
        if tin[u] > tin[v]:
            l, r = tin[v], tin[u] + 1
            left.append((r, l) if directed else (l, r))
        else:
            left.append((tin[u], tin[v] + 1))
        left.extend(reversed(right))
        return left

    # 構築時の根を基準に、u の部分木に v が含まれるか O(1)
    def is_in_subtree(self, u, v):
        tin = self.tin
        return tin[u] <= tin[v] < tin[u] + self.siz[u]

    # u と v の距離を返す
    def get_distance(self, u, v):
        dep = self.dep
        return dep[u] + dep[v] - 2 * dep[self.lca(u, v)]

    # u-v のパスがviaを通るか（端点も含む）
    def is_on_path(self, u, v, via):
        anc_u = self.is_in_subtree(via, u)
        anc_v = self.is_in_subtree(via, v)
        return anc_u != anc_v or anc_u and self.lca(u, v) == via
