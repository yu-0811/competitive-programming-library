// problem: https://judge.yosupo.jp/problem/range_add_range_min
#include "algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    constexpr long long INF = 1LL << 60;
    auto op = [](long long x, long long y) { return x < y ? x : y; };
    auto mp = [](long long f, long long x) { return x + f; };
    auto comp = [](long long f, long long g) { return f + g; };
    lazy_segtree<long long, decltype(op), decltype(mp), decltype(comp), long long> tree(
        a, op, INF, mp, comp, 0LL);

    for (int i = 0; i < q; i++) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 0) {
            long long x;
            cin >> x;
            tree.apply(l, r, x);
        } else {
            cout << tree.prod(l, r) << '\n';
        }
    }
    return 0;
}
