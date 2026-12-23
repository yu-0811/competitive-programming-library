// problem: https://judge.yosupo.jp/problem/range_kth_smallest
#include "algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<int> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    WaveletMatrix<int> wm(a);
    for (int i = 0; i < Q; i++) {
        int l, r, k;
        cin >> l >> r >> k;
        cout << wm.kth_smallest(l, r, k) << '\n';
    }
    return 0;
}
