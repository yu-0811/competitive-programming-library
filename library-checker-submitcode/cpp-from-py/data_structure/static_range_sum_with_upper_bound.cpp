// problem: https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<tuple<int, int, int, int, int>> events;
    events.reserve(n + q);
    for (int i = 0; i < n; i++) {
        int a;
        cin >> a;
        events.emplace_back(a, 0, i, 0, 0);
    }
    for (int i = 0; i < q; i++) {
        int l, r, x;
        cin >> l >> r >> x;
        events.emplace_back(x, 1, l, r, i);
    }

    BIT cnt_bit(n), sum_bit(n);
    vector<long long> ans_cnt(q), ans_sum(q);
    for (const auto& [val, kind, v0, v1, idx] : tuple_sort(events, 2)) {
        if (kind == 0) {
            cnt_bit.add(v0, 1);
            sum_bit.add(v0, val);
        } else {
            ans_cnt[idx] = cnt_bit.prod(v0, v1);
            ans_sum[idx] = sum_bit.prod(v0, v1);
        }
    }

    for (int i = 0; i < q; i++) {
        cout << ans_cnt[i] << ' ' << ans_sum[i] << '\n';
    }
    return 0;
}
