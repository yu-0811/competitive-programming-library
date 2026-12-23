// problem: https://judge.yosupo.jp/problem/lca
#include "algorithm_library/cpp-from-py/graph/LCA.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<pair<int, int>> edges;
    edges.reserve(max(0, N - 1));
    for (int v = 1; v < N; v++) {
        int p;
        cin >> p;
        edges.emplace_back(p, v);
    }
    LCA tree(N, edges);
    for (int i = 0; i < Q; i++) {
        int u, v;
        cin >> u >> v;
        cout << tree.lca(u, v) << '\n';
    }
    return 0;
}
