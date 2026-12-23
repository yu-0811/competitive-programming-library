// problem: https://judge.yosupo.jp/problem/point_set_range_frequency
#include "algorithm_library/cpp-from-py/data_structure/SortedSet.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    unordered_map<int, vector<int>> init_pos;
    init_pos.reserve(n * 2 + 1);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        init_pos[a[i]].push_back(i);
    }
    unordered_map<int, SortedSet<int>> pos;
    pos.reserve((n + q) * 2 + 1);
    for (auto& [x, idxs] : init_pos) {
        pos.emplace(x, SortedSet<int>(idxs));
    }

    for (int i = 0; i < q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            int k, v;
            cin >> k >> v;
            int old = a[k];
            if (old == v) continue;
            pos[old].discard(k);
            a[k] = v;
            pos[v].add(k);
        } else {
            int l, r, x;
            cin >> l >> r >> x;
            auto it = pos.find(x);
            if (it == pos.end()) {
                cout << 0 << '\n';
            } else {
                cout << it->second.index(r) - it->second.index(l) << '\n';
            }
        }
    }
    return 0;
}
