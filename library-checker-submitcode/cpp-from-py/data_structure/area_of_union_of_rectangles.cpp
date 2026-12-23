// problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles
#include "algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp"
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<tuple<int, int, int, int>> rects(n);
    vector<int> ys;
    ys.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        int l, d, r, u;
        cin >> l >> d >> r >> u;
        rects[i] = {l, d, r, u};
        ys.push_back(d);
        ys.push_back(u);
    }

    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    int m = (int)ys.size() - 1;
    if (m <= 0) {
        cout << 0 << '\n';
        return 0;
    }

    vector<tuple<int, int, int, int>> events;
    events.reserve(2 * n);
    for (const auto& [l, d, r, u] : rects) {
        int di = lower_bound(ys.begin(), ys.end(), d) - ys.begin();
        int ui = lower_bound(ys.begin(), ys.end(), u) - ys.begin();
        events.emplace_back(l, 1, di, ui);
        events.emplace_back(r, -1, di, ui);
    }

    using S = pair<int, long long>;
    vector<S> init(m);
    for (int i = 0; i < m; i++) init[i] = {0, (long long)ys[i + 1] - ys[i]};
    auto op = [](S l, S r) -> S {
        if (l.first < r.first) return l;
        if (r.first < l.first) return r;
        return {l.first, l.second + r.second};
    };
    auto mp = [](int f, S v) -> S { return {v.first + f, v.second}; };
    auto comp = [](int f, int g) -> int { return f + g; };
    lazy_segtree<S, decltype(op), decltype(mp), decltype(comp), int> tree(
        init, op, S{1 << 30, 0}, mp, comp, 0);

    long long total_y = (long long)ys.back() - ys.front();
    long long ans = 0;
    int prev_x = 0;
    bool first = true;
    for (const auto& [x, delta, di, ui] : tuple_sort(events, 1)) {
        if (!first && x > prev_x) {
            auto [mn, cnt] = tree.prod(0, m);
            long long covered = total_y - (mn == 0 ? cnt : 0);
            ans += covered * (x - prev_x);
        }
        first = false;
        prev_x = x;
        tree.apply(di, ui, delta);
    }

    cout << ans << '\n';
    return 0;
}
