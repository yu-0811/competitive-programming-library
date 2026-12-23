#include <bits/stdc++.h>
using namespace std;

// 結合則だけを仮定する。半開区間 [l, r)。
template <class T, class Op> struct DisjointSparseTable {
    Op op;
    vector<vector<T>> table;
    DisjointSparseTable(const vector<T>& a, Op op) : op(op) {
        int n = a.size();
        for (int w = 1; w <= n; w *= 2) {
            auto& row = table.emplace_back(a);
            for (int m = w; m < n; m += 2 * w) {
                for (int i = m - 2; i >= m - w; --i)
                    row[i] = op(a[i], row[i + 1]);
                for (int i = m + 1; i < min(m + w, n); ++i)
                    row[i] = op(row[i - 1], a[i]);
            }
        }
    }
    T query(int l, int r) const {
        assert(0 <= l && l < r && !table.empty() && r <= (int)table[0].size());
        if (l == --r) return table[0][l];
        const auto& row = table[31 - __builtin_clz(l ^ r)];
        return op(row[l], row[r]);
    }
};
