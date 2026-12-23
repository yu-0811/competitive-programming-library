#include <bits/stdc++.h>
using namespace std;

// 頂点ごとに隣接リストの順で併合。rerooting<false> は根ごとの答えだけを返す。
// 通常は (答え, 子側の部分木, 親側の部分木)。部分木の状態は辺を渡る直前の値。
template <bool ReturnSubtrees = true, class W, class T, class Merge, class Vertex, class Edge>
auto rerooting(const vector<vector<pair<int, W>>>& g, T e, Merge merge, Vertex add_vertex,
               Edge add_edge) {
    int n = g.size();
    vector<int> parent(n, -1), order;
    vector<T> ans(n, e), down(ReturnSubtrees ? n : 0, e), up(ReturnSubtrees ? n : 0, e);
    if (n) order.push_back(0);
    for (int i = 0; i < n; i++) {
        int v = order[i];
        for (auto& [u, w] : g[v])
            if (u != parent[v]) {
                parent[u] = v;
                order.push_back(u);
            }
    }
    for (int i = n - 1; i > 0; --i) {
        int v = order[i];
        T x = e;
        const W* weight = nullptr;
        for (auto& [u, w] : g[v]) {
            if (u == parent[v])
                weight = &w;
            else
                x = merge(x, ans[u]);
        }
        x = add_vertex(x, v);
        if constexpr (ReturnSubtrees) down[v] = x;
        ans[v] = add_edge(x, *weight);
    }
    vector<T> right;
    for (int v : order) {
        int m = g[v].size();
        right.assign(m + 1, e);
        for (int i = m - 1; i >= 0; --i) {
            int u = g[v][i].first;
            right[i] = merge(u == parent[v] ? ans[v] : ans[u], right[i + 1]);
        }
        T left = e;
        for (int i = 0; i < m; ++i) {
            auto& [u, w] = g[v][i];
            T incoming = u == parent[v] ? ans[v] : ans[u];
            if (u != parent[v]) {
                T x = add_vertex(merge(left, right[i + 1]), v);
                if constexpr (ReturnSubtrees) up[u] = x;
                ans[u] = add_edge(x, w);
            }
            left = merge(left, incoming);
        }
        ans[v] = add_vertex(left, v);
    }
    if constexpr (ReturnSubtrees)
        return make_tuple(move(ans), move(down), move(up));
    else
        return ans;
}
