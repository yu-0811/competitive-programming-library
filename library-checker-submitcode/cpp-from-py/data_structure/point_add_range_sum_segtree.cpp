// problem: https://judge.yosupo.jp/problem/point_add_range_sum
#include "algorithm_library/cpp-from-py/data_structure/Segtree.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    auto op = [](long long lhs, long long rhs) { return lhs + rhs; };
    segtree<long long, decltype(op)> tree(a, op, 0LL);
    for (int i = 0; i < Q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            int p;
            long long x;
            cin >> p >> x;
            tree.add(p, x);
        } else {
            int l, r;
            cin >> l >> r;
            cout << (l < r ? tree.prod(l, r) : 0LL) << '\n';
        }
    }
    return 0;
}
