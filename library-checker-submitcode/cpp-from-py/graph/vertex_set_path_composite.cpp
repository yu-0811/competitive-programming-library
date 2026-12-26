// problem: https://judge.yosupo.jp/problem/vertex_set_path_composite
#include "algorithm_library/cpp-from-py/graph/LCA.cpp"
#include "algorithm_library/cpp-from-py/data_structure/Segtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    using F = array<long long, 3>;
    vector<F> functions(n);
    for (auto& [a, b, rev_b] : functions) {
        cin >> a >> b;
        rev_b = b;
    }
    vector<pair<int, int>> edges(n - 1);
    for (auto& [u, v] : edges) cin >> u >> v;
    LCA tree(n, edges);
    vector<F> init(n);
    for (int i = 0; i < n; ++i) init[i] = functions[tree.order[i]];
    // 順方向と逆方向で傾きは同じなので、切片だけ両方向を持つ。
    auto compose = [](F left, F right) -> F {
        auto [a, b, rev_b] = left;
        auto [c, d, rev_d] = right;
        return {a * c % MOD, (b * c + d) % MOD, (rev_d * a + rev_b) % MOD};
    };
    segtree<F, decltype(compose)> seg(init, compose, F{1, 0, 0});
    while (q--) {
        int t, u, v;
        long long x;
        cin >> t >> u >> v >> x;
        if (t == 0) {
            seg.set(tree.tin[u], F{v, x, x});
        } else {
            for (auto [l, r] : tree.path_segments(u, v, true)) {
                auto [a, b, rev_b] = seg.prod(min(l, r), max(l, r));
                x = (a * x + (l < r ? b : rev_b)) % MOD;
            }
            cout << x << '\n';
        }
    }
}
