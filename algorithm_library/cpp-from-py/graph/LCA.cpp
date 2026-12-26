#include <bits/stdc++.h>
using namespace std;

// 辺リストから重軽分解。構築・空間 O(n)、LCA O(log n)。
struct LCA {
    vector<int> par, dep, siz, tin, jmp, order;
    LCA(int n, const vector<pair<int, int>>& edges, int r = 0)
        : par(n + 1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1), order(n) {
        // 葉を取り除くとき、残っている隣接頂点の XOR がその葉の親になる。
        vector<int> deg(n + 1), heavy(n + 1, -1), leaves;
        leaves.reserve(n);
        for (auto [u, v] : edges) {
            ++deg[u];
            ++deg[v];
            par[u] ^= v;
            par[v] ^= u;
        }
        for (int u = 0; u <= n; ++u) {
            if (!deg[u]) par[u] = -1;
            if (deg[u] == 1 && u != r) leaves.push_back(u);
        }
        for (size_t i = 0; i < leaves.size(); ++i) {
            int u = leaves[i], v = par[u];
            siz[v] += siz[u];
            if (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;
            par[v] ^= u;
            if (--deg[v] == 1 && v != r) leaves.push_back(v);
        }

        // 逆順なら親の区間が確定済み。重い子を先頭、軽い子を末尾から詰める。
        par[r] = -1;
        dep[r] = 0;
        order[0] = r;
        auto& end = deg;
        end[r] = siz[r];
        for (auto it = leaves.rbegin(); it != leaves.rend(); ++it) {
            int u = *it, v = par[u];
            dep[u] = dep[v] + 1;
            if (u == heavy[v]) {
                tin[u] = tin[v] + 1;
                jmp[u] = jmp[v];
            } else {
                end[v] -= siz[u];
                tin[u] = end[v];
                jmp[u] = v;
            }
            end[u] = tin[u] + siz[u];
            order[tin[u]] = u;
        }
    }
    bool is_in_subtree(int u, int v) const { return tin[u] <= tin[v] && tin[v] < tin[u] + siz[u]; }
    int lca(int u, int v) const {
        if (tin[u] > tin[v]) swap(u, v);
        int l = tin[u];
        if (tin[v] < l + siz[u]) return u;
        do {
            v = jmp[v];
        } while (l < tin[v]);
        return v;
    }
    // jmp[v] は重いパスの先頭の親。範囲外なら -1。O(log n)
    int kth_ancestor(int v, int k) const {
        if (k < 0 || k > dep[v]) return -1;
        int target = dep[v] - k;
        while (jmp[v] >= 0 && dep[jmp[v]] >= target) v = jmp[v];
        return order[tin[v] - (dep[v] - target)];
    }
    // u から v に向かって k 辺進んだ頂点。範囲外なら -1。O(log n)
    int jump(int u, int v, int k) const {
        int a = lca(u, v), up = dep[u] - dep[a];
        if (k <= up) return kth_ancestor(u, k);
        return kth_ancestor(v, up + dep[v] - dep[a] - k);
    }
    // v 自身を含む部分木の order 上の半開区間 [l, r)。O(1)
    pair<int, int> subtree_range(int v) const { return {tin[v], tin[v] + siz[v]}; }
    // 両端を含む u → v の半開区間列。directed なら逆向きは (r, l) で返す。O(log n)
    vector<pair<int, int>> path_segments(int u, int v, bool directed = false) const {
        int d = dep[lca(u, v)];
        vector<pair<int, int>> left, right;
        while (jmp[u] >= 0 && dep[jmp[u]] >= d) {
            int p = jmp[u], r = tin[u] + 1, l = r - (dep[u] - dep[p]);
            if (directed) swap(l, r);
            left.emplace_back(l, r);
            u = p;
        }
        while (jmp[v] >= 0 && dep[jmp[v]] >= d) {
            int p = jmp[v], r = tin[v] + 1;
            right.emplace_back(r - (dep[v] - dep[p]), r);
            v = p;
        }
        int l = min(tin[u], tin[v]), r = max(tin[u], tin[v]) + 1;
        if (directed && tin[u] > tin[v]) swap(l, r);
        left.emplace_back(l, r);
        left.insert(left.end(), right.rbegin(), right.rend());
        return left;
    }
    int get_distance(int u, int v) const { return dep[u] + dep[v] - 2 * dep[lca(u, v)]; }
    bool is_on_path(int u, int v, int via) const {
        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);
        return a != b || (a && lca(u, v) == via);
    }
};
