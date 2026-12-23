// problem: https://judge.yosupo.jp/problem/jump_on_tree
#include "algorithm_library/cpp-from-py/graph/LCA.cpp"
#include "algorithm_library/cpp-from-py/techniques/Doubling.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<pair<int, int>> edges(N - 1);
    for (int i = 0; i < N - 1; i++) {
        cin >> edges[i].first >> edges[i].second;
    }
    LCA tree(N, edges);
    vector<int> nxt(N);
    for (int i = 0; i < N; i++) {
        nxt[i] = max(0, tree.par[i]);
    }
    auto dp = doubling(nxt, N - 1);
    for (int i = 0; i < Q; i++) {
        int u, v, k;
        cin >> u >> v >> k;
        int ancestor = tree.lca(u, v);
        int up = tree.dep[u] - tree.dep[ancestor];
        int distance = up + tree.dep[v] - tree.dep[ancestor];
        if (k > distance) {
            cout << -1 << '\n';
        } else if (k <= up) {
            cout << query(dp, u, k) << '\n';
        } else {
            cout << query(dp, v, distance - k) << '\n';
        }
    }
    return 0;
}
