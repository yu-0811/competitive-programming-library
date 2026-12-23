// problem: https://judge.yosupo.jp/problem/range_set_range_composite
#include "algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    using S = tuple<long long, long long, int>;
    using F = pair<long long, long long>;
    vector<S> values(n);
    for (int i = 0; i < n; i++) {
        long long a, b;
        cin >> a >> b;
        values[i] = {a, b, 1};
    }

    long long pow_a[21], pow_b[21];
    long long cache_c = -2, cache_d = -2;
    int cache_max = 0;

    auto op = [](S l, S r) -> S {
        auto [a1, b1, l1] = l;
        auto [a2, b2, l2] = r;
        return {a2 * a1 % MOD, (a2 * b1 + b2) % MOD, l1 + l2};
    };
    auto mp = [&](F f, S v) -> S {
        auto [c, d] = f;
        if (c == -1) return v;
        int length = get<2>(v);
        if (length == 0) return {1, 0, 0};
        if (length == 1) return {c, d, 1};
        if (c != cache_c || d != cache_d) {
            cache_c = c;
            cache_d = d;
            pow_a[0] = c;
            pow_b[0] = d;
            cache_max = 0;
        }
        int need = 31 - __builtin_clz(length);
        while (cache_max < need) {
            long long pa = pow_a[cache_max];
            long long pb = pow_b[cache_max];
            cache_max++;
            pow_a[cache_max] = pa * pa % MOD;
            pow_b[cache_max] = (pa * pb + pb) % MOD;
        }
        if ((length & (length - 1)) == 0) {
            return {pow_a[need], pow_b[need], length};
        }
        long long ra = 1, rb = 0;
        int k = length, bit = 0;
        while (k) {
            if (k & 1) {
                long long pa = pow_a[bit];
                long long pb = pow_b[bit];
                ra = pa * ra % MOD;
                rb = (pa * rb + pb) % MOD;
            }
            k >>= 1;
            bit++;
        }
        return {ra, rb, length};
    };
    auto comp = [](F f, F g) -> F { return f.first == -1 ? g : f; };
    lazy_segtree<S, decltype(op), decltype(mp), decltype(comp), F> tree(
        values, op, S{1, 0, 0}, mp, comp, F{-1, 0});

    for (int i = 0; i < q; i++) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 0) {
            long long c, d;
            cin >> c >> d;
            tree.apply(l, r, F{c, d});
        } else {
            long long x;
            cin >> x;
            auto [a, b, _] = tree.prod(l, r);
            cout << (a * x + b) % MOD << '\n';
        }
    }
    return 0;
}
