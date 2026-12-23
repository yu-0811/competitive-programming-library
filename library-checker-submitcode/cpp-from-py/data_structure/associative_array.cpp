// problem: https://judge.yosupo.jp/problem/associative_array
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int Q;
    cin >> Q;
    vector<pair<long long, long long>> ops;
    ops.reserve(Q);
    vector<long long> ans;
    for (int i = 0; i < Q; i++) {
        int t;
        long long k;
        cin >> t >> k;
        if (t == 0) {
            long long v;
            cin >> v;
            ops.emplace_back(k, v);
        } else {
            // 書き込む値は非負なので、読み出しは出力先を負数で記録する。
            ops.emplace_back(k, ~static_cast<long long>(ans.size()));
            ans.push_back(0);
        }
    }

    // 同じキーの操作は入力順のまま処理する。
    long long prev = -1;
    long long value = 0;
    for (const auto& [key, x] : tuple_sort(ops, 1)) {
        if (key != prev) {
            prev = key;
            value = 0;
        }
        if (x < 0) {
            ans[~x] = value;
        } else {
            value = x;
        }
    }
    for (long long x : ans) cout << x << '\n';
    return 0;
}
