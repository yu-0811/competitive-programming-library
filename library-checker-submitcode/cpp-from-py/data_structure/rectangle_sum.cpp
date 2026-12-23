// problem: https://judge.yosupo.jp/problem/rectangle_sum
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<tuple<int, int, int, int, int, int>> events;
    events.reserve(n + 2 * q);
    vector<int> ys;
    ys.reserve(n);
    for (int i = 0; i < n; i++) {
        int x, y, w;
        cin >> x >> y >> w;
        ys.push_back(y);
        events.emplace_back(x, 1, y, w, 0, 0);
    }
    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    for (int i = 0; i < q; i++) {
        int l, d, r, u;
        cin >> l >> d >> r >> u;
        int a = lower_bound(ys.begin(), ys.end(), d) - ys.begin();
        int b = lower_bound(ys.begin(), ys.end(), u) - ys.begin();
        events.emplace_back(l, 0, a, b, i, -1);
        events.emplace_back(r, 0, a, b, i, 1);
    }

    // x が同じなら点の追加より先に区間和を求め、x 未満の点だけを数える。
    BIT bit(ys.size());
    vector<long long> ans(q, 0);
    for (const auto& [_, kind, v0, v1, v2, v3] : tuple_sort(events, 2)) {
        if (kind) {
            int idx = lower_bound(ys.begin(), ys.end(), v0) - ys.begin();
            bit.add(idx, v1);
        } else {
            ans[v2] += v3 * bit.prod(v0, v1);
        }
    }
    for (int i = 0; i < q; i++) cout << ans[i] << '\n';
    return 0;
}
