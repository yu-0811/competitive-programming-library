// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
#include "algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp"
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> values(n);
    for (int i = 0; i < n; i++) {
        cin >> values[i];
    }
    vector<vector<int>> G(n);
    for (int child = 1; child < n; child++) {
        int parent;
        cin >> parent;
        int u = n - 1 - parent, v = n - 1 - child;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    auto [tin, tout, order] = euler_tour(G, n - 1);
    vector<long long> init(n);
    for (int i = 0; i < n; i++) {
        init[i] = values[n - 1 - order[i]];
    }
    BIT bit(move(init));
    for (int i = 0; i < q; i++) {
        int t, idx;
        cin >> t >> idx;
        int v = n - 1 - idx;
        if (t == 0) {
            long long x;
            cin >> x;
            bit.add(tin[v], x);
        } else {
            cout << bit.prod(tin[v], tout[v]) << '\n';
        }
    }
    return 0;
}
