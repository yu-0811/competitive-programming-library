#include <bits/stdc++.h>
using namespace std;

// 辺リストから重軽分解。構築・空間 O(n)、LCA O(log n)。
struct LCA {
    vector<int> par, dep, siz, tin, jmp;
    LCA(int n, const vector<pair<int, int>>& edges, int r = 0)
        : par(n + 1, -1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {
        vector<vector<int>> g(n + 1);
        for (auto [u, v] : edges) {
            g[u].push_back(v);
            g[v].push_back(u);
        }
        vector<int> ord{r}, heavy(n + 1, -1);
        dep[r] = 0;
        for (int i = 0; i < (int)ord.size(); ++i) {
            int v = ord[i];
            for (int u : g[v])
                if (u != par[v]) {
                    par[u] = v;
                    dep[u] = dep[v] + 1;
                    ord.push_back(u);
                }
        }
        for (int i = int(ord.size()) - 1; i > 0; --i) {
            int u = ord[i], v = par[u];
            siz[v] += siz[u];
            if (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;
        }
        int t = 0;
        vector<int> st{r};
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            tin[v] = t++;
            for (int u : g[v])
                if (u != par[v] && u != heavy[v]) {
                    jmp[u] = v;
                    st.push_back(u);
                }
            if (heavy[v] != -1) {
                jmp[heavy[v]] = jmp[v];
                st.push_back(heavy[v]);
            }
        }
    }
    bool is_in_subtree(int u, int v) const { return tin[u] <= tin[v] && tin[v] < tin[u] + siz[u]; }
    int lca(int u, int v) const {
        if (tin[u] > tin[v]) swap(u, v);
        if (is_in_subtree(u, v)) return u;
        while (tin[u] < tin[v])
            v = jmp[v];
        return v;
    }
    int get_distance(int u, int v) const { return dep[u] + dep[v] - 2 * dep[lca(u, v)]; }
    bool is_on_path(int u, int v, int via) const {
        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);
        return a != b || (a && lca(u, v) == via);
    }
};
