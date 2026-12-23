// problem: https://judge.yosupo.jp/problem/bipartitematching
#include "algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, e;
    cin >> n >> m >> e;
    vector<vector<int>> g(n);
    for (int i = 0; i < e; i++) {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
    }
    auto p = hopcroft_karp(g, m);
    vector<pair<int, int>> ans;
    for (int u = 0; u < n; u++) {
        if (p[u] >= 0) ans.emplace_back(u, p[u]);
    }
    cout << ans.size() << '\n';
    for (auto [u, v] : ans) {
        cout << u << ' ' << v << '\n';
    }
    return 0;
}
