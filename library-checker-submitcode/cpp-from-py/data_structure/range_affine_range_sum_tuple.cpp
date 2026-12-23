// problem: https://judge.yosupo.jp/problem/range_affine_range_sum
#include "algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    using S = tuple<long long, int>;
    using F = tuple<long long, long long>;
    vector<S> values(N);
    for (int i = 0; i < N; i++) {
        long long a;
        cin >> a;
        values[i] = {a, 1};
    }
    auto op = [](S l, S r) -> S {
        long long s = get<0>(l) + get<0>(r);
        if (s >= MOD) s -= MOD;
        return {s, get<1>(l) + get<1>(r)};
    };
    auto mp = [](F f, S v) -> S {
        auto [a, b] = f;
        auto [total, length] = v;
        return {(a * total + b * length) % MOD, length};
    };
    auto comp = [](F f, F g) -> F {
        auto [a, b] = f;
        auto [c, d] = g;
        return {a * c % MOD, (a * d + b) % MOD};
    };
    TupleLazySegtree<S, decltype(op), decltype(mp), decltype(comp), F> tree(
        values, op, S{0, 0}, mp, comp, F{1, 0}, Columns2{}, Columns2{});

    for (int i = 0; i < Q; i++) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 0) {
            long long b, c;
            cin >> b >> c;
            tree.apply(l, r, F{b, c});
        } else {
            cout << get<0>(tree.prod(l, r)) << '\n';
        }
    }
    return 0;
}
