// problem: https://judge.yosupo.jp/problem/range_affine_point_get
#include "algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    using F = pair<long long, long long>;
    auto op = [](long long, long long) -> long long { return 0LL; };
    auto mp = [](F f, long long x) -> long long {
        return (f.first * x + f.second) % MOD;
    };
    auto comp = [](F f, F g) -> F {
        return {f.first * g.first % MOD, (f.first * g.second + f.second) % MOD};
    };
    lazy_segtree<long long, decltype(op), decltype(mp), decltype(comp), F> tree(
        a, op, 0LL, mp, comp, F{1, 0});

    for (int i = 0; i < q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            int l, r;
            long long b, c;
            cin >> l >> r >> b >> c;
            tree.apply(l, r, F{b, c});
        } else {
            int idx;
            cin >> idx;
            cout << tree.get(idx) << '\n';
        }
    }
    return 0;
}
