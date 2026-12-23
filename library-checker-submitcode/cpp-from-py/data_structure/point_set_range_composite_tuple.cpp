// problem: https://judge.yosupo.jp/problem/point_set_range_composite
#include "algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    using F = pair<long long, long long>;
    vector<F> functions(N);
    for (int i = 0; i < N; i++) cin >> functions[i].first >> functions[i].second;
    auto compose = [](F left, F right) -> F {
        return {
            left.first * right.first % MOD,
            (left.second * right.first + right.second) % MOD,
        };
    };
    TupleSegtree<F, decltype(compose)> tree(functions, compose, F{1, 0}, Columns2{});
    for (int i = 0; i < Q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            int p;
            long long a, b;
            cin >> p >> a >> b;
            tree.set(p, F{a, b});
        } else {
            int l, r;
            long long x;
            cin >> l >> r >> x;
            auto [a, b] = tree.prod(l, r);
            cout << (a * x + b) % MOD << '\n';
        }
    }
    return 0;
}
