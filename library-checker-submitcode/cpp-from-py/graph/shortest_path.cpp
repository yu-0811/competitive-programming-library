// problem: https://judge.yosupo.jp/problem/shortest_path
#include "algorithm_library/cpp-from-py/graph/CSR.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, s, t;
    cin >> n >> m >> s >> t;
    Graph<long long> g(n, m);
    for (int i = 0; i < m; i++) {
        int u, v;
        long long c;
        cin >> u >> v >> c;
        g.add_edge(u, v, c);
    }

    const long long INF = 1e18;
    vector<long long> dist(n, INF);
    vector<int> prev(n, -1);
    dist[s] = 0;
    using P = pair<long long, int>;
    priority_queue<P, vector<P>, greater<P>> hq;
    hq.emplace(0, s);
    while (!hq.empty()) {
        auto [d, u] = hq.top();
        hq.pop();
        if (d > dist[u]) continue;
        if (u == t) break;
        for (const auto& [v, c] : g.get_edges(u)) {
            long long nd = d + *c;
            if (nd < dist[v]) {
                dist[v] = nd;
                prev[v] = u;
                hq.emplace(nd, v);
            }
        }
    }

    if (dist[t] == INF) {
        cout << -1 << '\n';
        return 0;
    }

    vector<int> path;
    for (int cur = t; cur != -1; cur = prev[cur]) path.push_back(cur);
    reverse(path.begin(), path.end());
    cout << dist[t] << ' ' << (int)path.size() - 1 << '\n';
    for (int i = 0; i + 1 < (int)path.size(); i++) {
        cout << path[i] << ' ' << path[i + 1] << '\n';
    }
    return 0;
}
