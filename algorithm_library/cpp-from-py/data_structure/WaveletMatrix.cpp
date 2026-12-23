#include <bits/stdc++.h>
using namespace std;

// 座標圧縮した静的配列。半開区間 [l,r)、順位 k は 0 始まり。
template <class T> struct WaveletMatrix {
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

    int n, m = 0;
    bool dense = false;
    conditional_t<is_integral_v<T>, T, int> offset = 0;
    vector<T> values;
    vector<Level> levels;

    int rank(const T& x) const {
        if constexpr (is_integral_v<T>) {
            if (dense) {
                if (x < offset) return 0;
                __int128_t d = __int128_t(x) - __int128_t(offset);
                return d >= m ? m : (int)d;
            }
        }
        return (int)(lower_bound(values.begin(), values.end(), x) - values.begin());
    }
    bool matches(int i, const T& x) const {
        if constexpr (is_integral_v<T>) {
            if (dense) return !(x < offset) && __int128_t(x) - __int128_t(offset) == i;
        }
        return !(x < values[i]);
    }
    T decode(int i) const {
        if constexpr (is_integral_v<T>) {
            if (dense) return static_cast<T>(__int128_t(offset) + i);
        }
        return values[i];
    }

    explicit WaveletMatrix(const vector<T>& data) : n(data.size()) {
        if (!n) return;
        vector<int> a(n);
        if constexpr (is_integral_v<T>) {
            auto [lo_it, hi_it] = minmax_element(data.begin(), data.end());
            __int128_t span = __int128_t(*hi_it) - __int128_t(*lo_it);
            if (span <= 2LL * n) {
                dense = true;
                offset = *lo_it;
                m = (int)span + 1;
                for (int i = 0; i < n; ++i)
                    a[i] = (int)(__int128_t(data[i]) - __int128_t(offset));
            }
        }
        if (!dense) {
            values.reserve(n);
            if constexpr (is_trivially_copyable_v<T> && sizeof(T) <= 16) {
                vector<pair<T, int>> ord(n);
                for (int i = 0; i < n; ++i) ord[i] = {data[i], i};
                sort(ord.begin(), ord.end(),
                     [](const auto& x, const auto& y) { return x.first < y.first; });
                for (const auto& [val, idx] : ord) {
                    if (values.empty() || values.back() < val) values.push_back(val);
                    a[idx] = (int)values.size() - 1;
                }
            } else {
                vector<int> ord(n);
                iota(ord.begin(), ord.end(), 0);
                sort(ord.begin(), ord.end(), [&](int i, int j) { return data[i] < data[j]; });
                for (int idx : ord) {
                    if (values.empty() || values.back() < data[idx]) values.push_back(data[idx]);
                    a[idx] = (int)values.size() - 1;
                }
            }
            m = (int)values.size();
        }
        vector<int> ones(n);
        for (int bit = m > 1 ? 1 << (31 - __builtin_clz(m - 1)) : 0; bit; bit >>= 1) {
            auto& level = levels.emplace_back(bit, n);
            int z = 0, o = 0;
            for (int i = 0; i < n; ++i) {
                int x = a[i];
                if (!(x & bit)) {
                    level.blocks[i >> 6].bit |= 1ULL << (i & 63);
                    a[z++] = x;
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
            if (bit > 1 && o > 0) copy_n(ones.begin(), o, a.begin() + z);
        }
    }
    T kth_smallest(int l, int r, int k) const {
        assert(0 <= l && l <= r && r <= n && 0 <= k && k < r - l);
        int x = 0;
        for (const auto& level : levels) {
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
        return decode(x);
    }
    T kth_largest(int l, int r, int k) const { return kth_smallest(l, r, r - l - 1 - k); }
    // x 未満の個数と x の個数を同時に求める。
    pair<int, int> counts(int l, int r, const T& x) const {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return {0, 0};
        int i = rank(x);
        if (i >= m) return {r - l, 0};
        bool eq = matches(i, x);
        if (i == 0 && !eq) return {0, 0};
        int less = 0;
        for (const auto& level : levels) {
            int a = level.rank0(l), b = level.rank0(r);
            if (i & level.bit) {
                less += b - a;
                l += level.mid - a;
                r += level.mid - b;
            } else {
                l = a;
                r = b;
            }
            if (l == r) break;
        }
        return {less, eq ? r - l : 0};
    }
    int count(int l, int r, const T& x) const {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return 0;
        int i = rank(x);
        if (i >= m || !matches(i, x)) return 0;
        for (const auto& level : levels) {
            int a = level.rank0(l), b = level.rank0(r);
            if (i & level.bit) {
                l += level.mid - a;
                r += level.mid - b;
            } else {
                l = a;
                r = b;
            }
            if (l == r) return 0;
        }
        return r - l;
    }
    int count_lt(int l, int r, const T& x) const {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return 0;
        int i = rank(x);
        if (i <= 0) return 0;
        if (i >= m) return r - l;
        int less = 0;
        for (const auto& level : levels) {
            int a = level.rank0(l), b = level.rank0(r);
            if (i & level.bit) {
                less += b - a;
                l += level.mid - a;
                r += level.mid - b;
            } else {
                l = a;
                r = b;
            }
            if (l == r) break;
        }
        return less;
    }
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
