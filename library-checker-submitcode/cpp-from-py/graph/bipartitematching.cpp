// problem: https://judge.yosupo.jp/problem/bipartitematching
#include "algorithm_library/cpp-from-py/graph/maxflow.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int L, R, M;
    cin >> L >> R >> M;
    int source = L + R, sink = L + R + 1;
    maximum_flow flow(L + R + 2);
    vector<tuple<int, int, int>> edges;
    edges.reserve(M);
    for (int i = 0; i < M; i++) {
        int u, v;
        cin >> u >> v;
        flow.add_edge(u, L + v, 1);
        edges.emplace_back(u, v, (int)flow.G[u].size() - 1);
    }
    for (int u = 0; u < L; u++) {
        flow.add_edge(source, u, 1);
    }
    for (int v = 0; v < R; v++) {
        flow.add_edge(L + v, sink, 1);
    }
    cout << flow.maxflow(source, sink) << '\n';
    for (auto [u, v, idx] : edges) {
        if (flow.G[u][idx].cap == 0) {
            cout << u << ' ' << v << '\n';
        }
    }
    return 0;
}
