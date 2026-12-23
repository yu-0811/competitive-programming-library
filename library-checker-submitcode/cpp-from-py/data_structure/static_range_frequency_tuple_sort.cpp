// problem: https://judge.yosupo.jp/problem/static_range_frequency
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<tuple<int, int, int>> events;
    events.reserve(n + 2 * q);
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        events.emplace_back(x, i, 0);
    }
    for (int i = 0; i < q; i++) {
        int l, r, x;
        cin >> l >> r >> x;
        // 同じ値・位置では、出現を数える前に区間端での累積個数を記録する。
        events.emplace_back(x, l, ~(2 * i));
        events.emplace_back(x, r, ~(2 * i + 1));
    }

    vector<int> prefix(2 * q, 0);
    int prev = -1;
    int count = 0;
    for (const auto& [x, _, event] : tuple_sort(events)) {
        if (x != prev) {
            prev = x;
            count = 0;
        }
        if (event < 0) {
            prefix[~event] = count;
        } else {
            count++;
        }
    }
    for (int i = 0; i < 2 * q; i += 2) {
        cout << prefix[i + 1] - prefix[i] << '\n';
    }
    return 0;
}
