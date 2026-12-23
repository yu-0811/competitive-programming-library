// problem: https://judge.yosupo.jp/problem/ordered_set
#include "algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> init(N);
    for (int i = 0; i < N; i++) cin >> init[i];
    SortedMultiset<long long> s(init);
    for (int i = 0; i < Q; i++) {
        int t;
        long long x;
        cin >> t >> x;
        if (t == 0) {
            if (!s.contains(x)) s.add(x);
        } else if (t == 1) {
            s.discard(x);
        } else if (t == 2) {
            cout << (x <= s.size() ? s[static_cast<int>(x) - 1] : -1LL) << '\n';
        } else if (t == 3) {
            cout << s.index_right(x) << '\n';
        } else if (t == 4) {
            auto y = s.lt(x + 1);
            cout << (y ? *y : -1LL) << '\n';
        } else {
            auto y = s.gt(x - 1);
            cout << (y ? *y : -1LL) << '\n';
        }
    }
    return 0;
}
