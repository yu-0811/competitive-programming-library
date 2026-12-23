// problem: https://judge.yosupo.jp/problem/staticrmq
#include "algorithm_library/cpp-from-py/data_structure/SparseTable.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<int> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    auto op = [](int a, int b) { return min(a, b); };
    SparseTable<int, decltype(op)> table(a, op);
    for (int i = 0; i < Q; i++) {
        int l, r;
        cin >> l >> r;
        cout << table.query(l, r) << '\n';
    }
    return 0;
}
