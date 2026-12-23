#include <bits/stdc++.h>
using namespace std;

// 座標圧縮した静的配列。半開区間 [l,r)、順位 k は 0 始まり。
template <class T> struct WaveletMatrix {
    struct Level {
        int bit, mid = 0;
        vector<uint64_t> zeros;
        vector<int> prefix;
        Level(int bit, int n) : bit(bit), zeros(n / 64 + 1), prefix(zeros.size()) {}
        int rank0(int r) const {
            return prefix[r / 64] + __builtin_popcountll(zeros[r / 64] & ((1ULL << (r % 64)) - 1));
        }
    };
    int n;
    vector<T> values;
    vector<Level> levels;
    int rank(const T& x) const {
        return lower_bound(values.begin(), values.end(), x) - values.begin();
    }
    explicit WaveletMatrix(const vector<T>& data) : n(data.size()) {
        set<T> unique(data.begin(), data.end());
        values.assign(unique.begin(), unique.end());
        vector<int> a(n), tmp(n);
        for (int i = 0; i < n; i++)
            a[i] = rank(data[i]);
        int m = values.size();
        for (int bit = m > 1 ? 1 << (31 - __builtin_clz(m - 1)) : 0; bit; bit >>= 1) {
            auto& level = levels.emplace_back(bit, n);
            for (int i = 0; i < n; i++)
                if (!(a[i] & bit)) level.zeros[i / 64] |= 1ULL << (i % 64);
            for (int i = 0; i < (int)level.zeros.size(); i++) {
                level.prefix[i] = level.mid;
                level.mid += __builtin_popcountll(level.zeros[i]);
            }
            int zero = 0, one = level.mid;
            for (int x : a)
                tmp[x & bit ? one++ : zero++] = x;
            a.swap(tmp);
        }
    }
    T kth_smallest(int l, int r, int k) const {
        assert(0 <= l && l <= r && r <= n && 0 <= k && k < r - l);
        int x = 0;
        for (auto& level : levels) {
            int a = level.rank0(l), b = level.rank0(r);
            if (k < b - a) {
                l = a;
                r = b;
            } else {
                k -= b - a;
                x |= level.bit;
                l += level.mid - a;
                r += level.mid - b;
            }
        }
        return values[x];
    }
    T kth_largest(int l, int r, int k) const { return kth_smallest(l, r, r - l - 1 - k); }
    // x 未満の個数と x の個数を同時に求める。
    pair<int, int> counts(int l, int r, const T& x) const {
        assert(0 <= l && l <= r && r <= n);
        int i = rank(x), less = 0;
        if (i == (int)values.size()) return {r - l, 0};
        for (auto& level : levels) {
            int a = level.rank0(l), b = level.rank0(r);
            if (i & level.bit) {
                less += b - a;
                l += level.mid - a;
                r += level.mid - b;
            } else {
                l = a;
                r = b;
            }
        }
        return {less, values[i] == x ? r - l : 0};
    }
    int count(int l, int r, const T& x) const { return counts(l, r, x).second; }
    int count_lt(int l, int r, const T& x) const { return counts(l, r, x).first; }
    int range_freq(int l, int r, const T& lo, const T& hi) const {
        return lo < hi ? count_lt(l, r, hi) - count_lt(l, r, lo) : 0;
    }
    optional<T> prev_value(int l, int r, const T& x) const {
        int k = count_lt(l, r, x);
        if (!k) return nullopt;
        return kth_smallest(l, r, k - 1);
    }
    optional<T> next_value(int l, int r, const T& x) const {
        int k = count_lt(l, r, x);
        if (k == r - l) return nullopt;
        return kth_smallest(l, r, k);
    }
};
