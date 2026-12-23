#include <bits/stdc++.h>
using namespace std;

template <class T> auto range_frequency(const vector<T>& data) {
    int n = (int)data.size();
    vector<T> values;
    vector<int> offsets, indices;
    if (n > 0) {
        vector<pair<T, int>> ord(n);
        for (int i = 0; i < n; ++i) ord[i] = {data[i], i};
        sort(ord.begin(), ord.end());
        values.reserve(n);
        offsets.reserve(n + 1);
        indices.resize(n);
        for (int i = 0; i < n; ++i) {
            if (values.empty() || values.back() < ord[i].first) {
                values.push_back(ord[i].first);
                offsets.push_back(i);
            }
            indices[i] = ord[i].second;
        }
        offsets.push_back(n);
    }
    return [values = move(values), offsets = move(offsets),
            indices = move(indices)](int l, int r, const T& x) -> int {
        if (l >= r) return 0;
        auto it = lower_bound(values.begin(), values.end(), x);
        if (it == values.end() || x < *it) return 0;
        int id = (int)(it - values.begin());
        auto beg = indices.begin() + offsets[id];
        auto end = indices.begin() + offsets[id + 1];
        if (end - beg == 1) return (*beg >= l && *beg < r) ? 1 : 0;
        return (int)(lower_bound(beg, end, r) - lower_bound(beg, end, l));
    };
}

// ソート済み配列と元添字のビットベクトル木で区間内の値域個数を O(log n) で求める。
template <class T> struct MergeSortTree {
    static int popcnt64(uint64_t x) {
#ifdef __POPCNT__
        return __builtin_popcountll(x);
#else
        x -= (x >> 1) & 0x5555555555555555ULL;
        x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
        return (int)((((x + (x >> 4)) & 0x0f0f0f0f0f0f0f0fULL) * 0x0101010101010101ULL) >> 56);
#endif
    }
    struct Block {
        uint64_t bit = 0;
        uint32_t sum = 0;
    };
    struct Level {
        int bit, mid = 0;
        vector<Block> blocks;
        Level(int bit, int n) : bit(bit), blocks((n >> 6) + 1) {}
        int rank0(int r) const {
            const auto& blk = blocks[r >> 6];
            return (int)blk.sum + popcnt64(blk.bit & ((1ULL << (r & 63)) - 1));
        }
    };

    int n = 0;
    vector<T> values;
    vector<int> pos;
    vector<Level> levels;

    explicit MergeSortTree(const vector<T>& a) : n(a.size()) {
        if (!n) return;
        vector<pair<T, int>> ord(n);
        for (int i = 0; i < n; ++i) ord[i] = {a[i], i};
        sort(ord.begin(), ord.end());
        values.reserve(n);
        pos.resize(n);
        for (int i = 0; i < n; ++i) {
            values.push_back(move(ord[i].first));
            pos[i] = ord[i].second;
        }
        vector<int> cur = pos, ones(n);
        for (int bit = n > 1 ? 1 << (31 - __builtin_clz(n - 1)) : 0; bit; bit >>= 1) {
            auto& level = levels.emplace_back(bit, n);
            int z = 0, o = 0;
            for (int i = 0; i < n; ++i) {
                int x = cur[i];
                if (!(x & bit)) {
                    level.blocks[i >> 6].bit |= 1ULL << (i & 63);
                    cur[z++] = x;
                } else {
                    ones[o++] = x;
                }
            }
            uint32_t total = 0;
            for (auto& blk : level.blocks) {
                blk.sum = total;
                total += (uint32_t)popcnt64(blk.bit);
            }
            level.mid = (int)total;
            if (bit > 1 && o > 0) copy_n(ones.begin(), o, cur.begin() + z);
        }
    }

    int count_pos_lt(int lo, int hi, int bound) const {
        if (lo >= hi || bound <= 0) return 0;
        if (bound >= n) return hi - lo;
        int less = 0;
        for (const auto& level : levels) {
            int a = level.rank0(lo), b = level.rank0(hi);
            if (bound & level.bit) {
                less += b - a;
                lo += level.mid - a;
                hi += level.mid - b;
            } else {
                lo = a;
                hi = b;
            }
            if (lo == hi) break;
        }
        return less;
    }

    int count_pos_range(int lo, int hi, int l, int r) const {
        if (lo >= hi) return 0;
        if (l == 0 && r == n) return hi - lo;
        if (hi - lo <= 16) {
            int ans = 0;
            for (int i = lo; i < hi; ++i) ans += (pos[i] >= l && pos[i] < r);
            return ans;
        }
        return count_pos_lt(lo, hi, r) - count_pos_lt(lo, hi, l);
    }

    int query_leq(int l, int r, const T& x) const {
        l = max(l, 0);
        r = min(r, n);
        if (l >= r) return 0;
        int hi = (int)(upper_bound(values.begin(), values.end(), x) - values.begin());
        return count_pos_range(0, hi, l, r);
    }

    int query_range(int l, int r, const T& a, const T& b) const {
        l = max(l, 0);
        r = min(r, n);
        if (l >= r || !(a < b)) return 0;
        int lo = (int)(lower_bound(values.begin(), values.end(), a) - values.begin());
        if (lo == n || !(values[lo] < b)) return 0;
        int hi = (int)(lower_bound(values.begin() + lo + 1, values.end(), b) - values.begin());
        return count_pos_range(lo, hi, l, r);
    }
};
