// problem: https://judge.yosupo.jp/problem/majority_voting
#include "algorithm_library/cpp-from-py/data_structure/Segtree.cpp"
#include "algorithm_library/cpp-from-py/data_structure/SortedSet.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    unordered_map<int, vector<int>> init_pos;
    init_pos.reserve(n * 2 + 1);
    using S = pair<int, int>;
    vector<S> init_seg(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        init_pos[a[i]].push_back(i);
        init_seg[i] = {a[i], 1};
    }
    unordered_map<int, SortedSet<int>> pos;
    pos.reserve((n + q) * 2 + 1);
    for (auto& [x, idxs] : init_pos) {
        pos.emplace(x, SortedSet<int>(idxs));
    }

    auto op = [](S l, S r) -> S {
        if (l.first == r.first) return {l.first, l.second + r.second};
        if (l.second >= r.second) return {l.first, l.second - r.second};
        return {r.first, r.second - l.second};
    };
    segtree<S, decltype(op)> seg(init_seg, op, S{0, 0});

    for (int i = 0; i < q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            int p, x;
            cin >> p >> x;
            int old = a[p];
            if (old == x) continue;
            pos[old].discard(p);
            a[p] = x;
            pos[x].add(p);
            seg.set(p, S{x, 1});
        } else {
            int l, r;
            cin >> l >> r;
            auto [cand, cnt] = seg.prod(l, r);
            if (cnt > 0) {
                auto& s = pos[cand];
                if ((s.index(r) - s.index(l)) * 2 > r - l) {
                    cout << cand << '\n';
                } else {
                    cout << -1 << '\n';
                }
            } else {
                cout << -1 << '\n';
            }
        }
    }
    return 0;
}
