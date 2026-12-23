// problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence
#include "algorithm_library/cpp-from-py/data_structure/Segtree.cpp"
#include "algorithm_library/cpp-from-py/techniques/Compression.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    auto comp = compression(a);
    int m = *max_element(comp.begin(), comp.end()) + 1;

    using S = pair<int, int>;
    auto op = [](S l, S r) -> S { return l.first >= r.first ? l : r; };
    segtree<S, decltype(op)> seg(vector<S>(m, S{0, -1}), op, S{0, -1});
    vector<int> prev(n, -1);
    for (int i = 0; i < n; i++) {
        int c = comp[i];
        auto [best_len, best_idx] = seg.prod(0, c);
        int new_len = best_len + 1;
        prev[i] = best_idx;
        if (new_len > seg.get(c).first) {
            seg.set(c, S{new_len, i});
        }
    }

    auto [best_len, cur] = seg.prod(0, m);
    vector<int> path;
    path.reserve(best_len);
    while (cur != -1) {
        path.push_back(cur);
        cur = prev[cur];
    }
    reverse(path.begin(), path.end());
    cout << best_len << '\n';
    for (int i = 0; i < (int)path.size(); i++) {
        if (i) cout << ' ';
        cout << path[i];
    }
    cout << '\n';
    return 0;
}
