// problem: https://judge.yosupo.jp/problem/vertex_add_path_sum
#include "algorithm_library/cpp-from-py/graph/LCA.cpp"
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> values(n);
    for (auto& x : values) cin >> x;
    vector<pair<int, int>> edges(n - 1);
    for (auto& [u, v] : edges) cin >> u >> v;
    LCA tree(n, edges, n - 1);
    vector<long long> init(n);
    for (int i = 0; i < n; ++i) init[i] = values[tree.order[i]];
    BIT bit(move(init));
    while (q--) {
        int t, u, v;
        cin >> t >> u >> v;
        if (t == 0) {
            bit.add(tree.tin[u], v);
        } else {
            long long total = 0;
            for (auto [l, r] : tree.path_segments(u, v)) total += bit.prod(l, r);
            cout << total << '\n';
        }
    }
}
