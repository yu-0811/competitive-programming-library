#include <bits/stdc++.h>
using namespace std;

// 結合的かつ冪等な演算。半開区間 [l, r)。
template <class T, class Op> struct SparseTable {
    Op op;
    vector<vector<T>> tab;
    SparseTable(const vector<T>& a, Op op) : op(op), tab{a} {
        for (int w = 1; 2 * w <= (int)a.size(); w *= 2) {
            const auto& prev = tab.back();
            vector<T> row;
            row.reserve(prev.size() - w);
            for (int i = 0; i + w < (int)prev.size(); i++)
                row.push_back(op(prev[i], prev[i + w]));
            tab.push_back(move(row));
        }
    }
    T query(int l, int r) const {
        assert(0 <= l && l < r && r <= (int)tab[0].size());
        int k = 31 - __builtin_clz(r - l);
        return op(tab[k][l], tab[k][r - (1 << k)]);
    }
};
