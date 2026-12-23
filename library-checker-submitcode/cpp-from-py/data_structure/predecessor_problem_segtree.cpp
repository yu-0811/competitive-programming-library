// problem: https://judge.yosupo.jp/problem/predecessor_problem
#include "algorithm_library/cpp-from-py/data_structure/Segtree.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    string s;
    cin >> s;
    vector<int> v(N);
    for (int i = 0; i < N; i++) v[i] = s[i] - '0';
    auto add = [](int a, int b) { return a + b; };
    auto is_zero = [](int x) { return x == 0; };
    segtree<int, decltype(add)> tree(v, add, 0);

    for (int i = 0; i < Q; i++) {
        int t, k;
        cin >> t >> k;
        if (t < 2) {
            tree.set(k, 1 - t);
        } else if (t == 2) {
            cout << tree.get(k) << '\n';
        } else if (t == 3) {
            int x = tree.max_right(k, is_zero);
            cout << (x < N ? x : -1) << '\n';
        } else {
            cout << tree.min_left(k + 1, is_zero) - 1 << '\n';
        }
    }
    return 0;
}
