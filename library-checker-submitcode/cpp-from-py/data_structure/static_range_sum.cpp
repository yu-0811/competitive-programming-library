// problem: https://judge.yosupo.jp/problem/static_range_sum
#include "algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    auto add = [](long long a, long long b) { return a + b; };
    DisjointSparseTable<long long, decltype(add)> table(a, add);
    for (int i = 0; i < Q; i++) {
        int l, r;
        cin >> l >> r;
        cout << (l < r ? table.query(l, r) : 0LL) << '\n';
    }
    return 0;
}
