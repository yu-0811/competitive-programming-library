// problem: https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum
#include "algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    SegtreeBeats seg(move(a));
    for (int i = 0; i < Q; i++) {
        int t, l, r;
        cin >> t >> l >> r;
        if (t == 0) {
            long long b;
            cin >> b;
            seg.range_chmin(l, r, b);
        } else if (t == 1) {
            long long b;
            cin >> b;
            seg.range_chmax(l, r, b);
        } else if (t == 2) {
            long long b;
            cin >> b;
            seg.range_add(l, r, b);
        } else {
            cout << seg.range_sum(l, r) << '\n';
        }
    }
    return 0;
}
