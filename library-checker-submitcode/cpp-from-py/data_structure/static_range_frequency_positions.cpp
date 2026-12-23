// problem: https://judge.yosupo.jp/problem/static_range_frequency
#include "algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<int> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    auto count = range_frequency(a);
    for (int i = 0; i < Q; i++) {
        int l, r, x;
        cin >> l >> r >> x;
        cout << count(l, r, x) << '\n';
    }
    return 0;
}
