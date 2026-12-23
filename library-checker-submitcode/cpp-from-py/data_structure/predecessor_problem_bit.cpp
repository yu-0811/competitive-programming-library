// problem: https://judge.yosupo.jp/problem/predecessor_problem
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    string T;
    cin >> T;
    RangeAddBIT bit(N);
    int l = 0;
    for (int r = 0; r <= N; r++) {
        if (r == N || T[r] == '0') {
            if (l < r) bit.rangeadd(l, r, 1);
            l = r + 1;
        }
    }
    for (int i = 0; i < Q; i++) {
        int t, k;
        cin >> t >> k;
        if (t < 2) {
            int value = 1 - t;
            if ((T[k] - '0') != value) {
                bit.rangeadd(k, k + 1, 2 * value - 1);
                T[k] = static_cast<char>('0' + value);
            }
        } else if (t == 2) {
            cout << (T[k] - '0') << '\n';
        } else if (t == 3) {
            int x = bit.lower_bound(bit.prefix(k) + 1);
            cout << (x < N ? x : -1) << '\n';
        } else {
            long long w = bit.prefix(k + 1);
            cout << (w ? bit.lower_bound(w) : -1) << '\n';
        }
    }
    return 0;
}
