// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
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
    for (int v = 1; v < n; ++v) {
        cin >> edges[v - 1].first;
        edges[v - 1].second = v;
    }
    LCA tree(n, edges);
    vector<long long> init(n);
    for (int i = 0; i < n; ++i) init[i] = values[tree.order[i]];
    BIT bit(move(init));
    while (q--) {
        int t, v;
        cin >> t >> v;
        if (t == 0) {
            long long x;
            cin >> x;
            bit.add(tree.tin[v], x);
        } else {
            auto [l, r] = tree.subtree_range(v);
            cout << bit.prod(l, r) << '\n';
        }
    }
}
