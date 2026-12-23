#include <bits/stdc++.h>
using namespace std;

template <class T> struct ZobristHash {
    vector<T> A, B;
    vector<uint64_t> a{0}, b{0};
    unordered_map<T, array<vector<int>, 2>> pos;
    ZobristHash(const vector<T>& A, const vector<T>& B) : A(A), B(B) {
        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
        unordered_map<T, uint64_t> h;
        auto build = [&](const vector<T>& values, vector<uint64_t>& prefix, int side) {
            for (int i = 0; i < (int)values.size(); i++) {
                const auto& x = values[i];
                auto& row = pos[x][side];
                if (!h.count(x)) h[x] = rng() >> 3;
                prefix.push_back(prefix.back() ^ (row.empty() ? h[x] : 0));
                row.push_back(i);
            }
        };
        build(A, a, 0);
        build(B, b, 1);
    }
    // 接頭辞は 61 ビットのハッシュで O(1) 判定。
    bool isEqual(int ar, int br) const { return a[ar] == b[br]; }
    // 任意区間は各値の出現位置を調べて厳密に比較。短い区間は直接集合を作る。
    bool isEqual(int al, int ar, int bl, int br) const {
        if (al == ar || bl == br) return al == ar && bl == br;
        size_t width = ar - al + br - bl;
        if (width < pos.size() * (65 - __builtin_clzll(A.size() + B.size())))
            return unordered_set<T>(A.begin() + al, A.begin() + ar) ==
                   unordered_set<T>(B.begin() + bl, B.begin() + br);
        auto has = [](const vector<int>& p, int l, int r) {
            auto it = lower_bound(p.begin(), p.end(), l);
            return it != p.end() && *it < r;
        };
        for (auto& [x, p] : pos)
            if (has(p[0], al, ar) != has(p[1], bl, br)) return false;
        return true;
    }
};
