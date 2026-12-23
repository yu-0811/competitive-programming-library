// problem: https://judge.yosupo.jp/problem/range_affine_range_sum
#include "algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    using S = pair<long long, int>;
    using F = pair<long long, long long>;
    vector<S> values(N);
    for (int i = 0; i < N; i++) {
        long long a;
        cin >> a;
        values[i] = {a, 1};
    }
    auto op = [](S l, S r) -> S {
        long long s = l.first + r.first;
        if (s >= MOD) s -= MOD;
        return {s, l.second + r.second};
    };
    auto mp = [](F f, S v) -> S {
        return {(f.first * v.first + f.second * v.second) % MOD, v.second};
    };
    auto comp = [](F f, F g) -> F {
        return {f.first * g.first % MOD, (f.first * g.second + f.second) % MOD};
    };
    lazy_segtree<S, decltype(op), decltype(mp), decltype(comp), F> tree(
        values, op, S{0, 0}, mp, comp, F{1, 0});

    for (int i = 0; i < Q; i++) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 0) {
            long long b, c;
            cin >> b >> c;
            tree.apply(l, r, F{b, c});
        } else {
            cout << tree.prod(l, r).first << '\n';
        }
    }
    return 0;
}
