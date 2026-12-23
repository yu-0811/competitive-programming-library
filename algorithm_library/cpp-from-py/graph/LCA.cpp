#include <bits/stdc++.h>
using namespace std;

// 辺リストから重軽分解。構築・空間 O(n)、LCA O(log n)。
struct LCA {
    vector<int> par, dep, siz, tin, jmp;
    LCA(int n, const vector<pair<int, int>>& edges, int r = 0)
        : par(n + 1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {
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
    int get_distance(int u, int v) const { return dep[u] + dep[v] - 2 * dep[lca(u, v)]; }
    bool is_on_path(int u, int v, int via) const {
        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);
        return a != b || (a && lca(u, v) == via);
    }
};
