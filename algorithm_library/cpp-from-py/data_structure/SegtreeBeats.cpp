#include <bits/stdc++.h>
using namespace std;

// 参考 https://judge.yosupo.jp/submission/426477 (YuuuT)
// 0-index、半開区間 [l,r)。要素は (-inf,inf)、和と遅延加算は符号付き64ビット。
// eager=false では和を必要な時点で復元する。true では更新時に復元し、all_sum は O(1)。
class SegtreeBeats {
    using T = long long;
    enum Update { Chmin, Chmax, Add, Assign };
    enum Query { Sum, Min, Max };
    static constexpr int block = 16;

    // nlo>0 は第2極値まで確定、-1 は和まで確定、0 は両端の値域だけ確定。
    // split!=0 は前半と後半がそれぞれ定数。符号で大小の順を区別する。
    struct Node {
        T lo, hi, lo2, hi2, total, add;
        int nlo, nhi, split;
        bool clip;

        void flat(T x, int len) {
            lo = hi = x;
            lo2 = LLONG_MAX;
            hi2 = LLONG_MIN;
            nlo = nhi = len;
            total = x * len;
            split = 0;
            add = 0;
            clip = false;
        }
        void pair_values(T a, T b, int count, int len) {
            lo = hi2 = a;
            hi = lo2 = b;
            nlo = count;
            nhi = len - count;
            total = a * nlo + b * nhi;
            clip = true;
        }
        void runs(T a, T b, int k, int len) {
            if (k <= 0 || a == b) return flat(b, len);
            if (k >= len) return flat(a, len);
            if (a < b)
                pair_values(a, b, k, len);
            else
                pair_values(b, a, len - k, len);
            split = a < b ? k : -k;
            add = 0;
            clip = false;
        }
        T first() const { return split > 0 ? lo : hi; }
        T last() const { return split > 0 ? hi : lo; }
        T value(T raw, int offset) const {
            if (split) return offset < abs(split) ? first() : last();
            return clamp(raw + add, lo, hi);
        }
        void shift(T x, int len) {
            if (lo == hi) return flat(lo + x, len);
            lo += x;
            hi += x;
            if (nlo) total += x * len;
            if (nlo > 0) {
                lo2 += x;
                hi2 += x;
            }
            if (!split) add += x;
        }
        void cap(T x, int len) {
            if (hi <= x) return;
            if (x <= lo) return flat(x, len);
            if (nlo > 0 && x > hi2) {
                total += (x - hi) * nhi;
                if (lo2 == hi) lo2 = x;
            } else if (nlo > 0 && x <= lo2)
                return pair_values(lo, x, nlo, len);
            else
                nlo = 0;
            hi = x;
            clip = true;
        }
        void floor_at(T x, int len) {
            if (x <= lo) return;
            if (x >= hi) return flat(x, len);
            if (nlo > 0 && x < lo2) {
                total += (x - lo) * nlo;
                if (hi2 == lo) hi2 = x;
            } else if (nlo > 0 && x >= hi2)
                return pair_values(x, hi, len - nhi, len);
            else
                nlo = 0;
            lo = x;
            clip = true;
        }
        // 更新の境界では集約を省き、遅延写像だけを合成する。
        void inherit(const Node& p, int offset, int len, bool updating) {
            if (p.lo == p.hi) return flat(p.lo, len);
            if (p.split) return runs(p.first(), p.last(), abs(p.split) - offset, len);
            if (updating && p.clip && !split) {
                lo = clamp(lo + p.add, p.lo, p.hi);
                hi = clamp(hi + p.add, p.lo, p.hi);
                if (lo == hi) return flat(lo, len);
                add += p.add;
                clip = true;
                nlo = 0;
                return;
            }
            if (p.add) shift(p.add, len);
            if (p.clip) {
                if (nlo > 0 && hi2 <= p.lo) {
                    floor_at(p.lo, len);
                    cap(p.hi, len);
                } else {
                    cap(p.hi, len);
                    floor_at(p.lo, len);
                }
            }
        }
        void join(const Node& a, const Node& b, int len, bool full) {
            lo = min(a.lo, b.lo);
            hi = max(a.hi, b.hi);
            if (lo == hi) return flat(lo, len);
            add = 0;
            clip = false;
            split = 0;
            nlo = 0;
            if (!a.nlo || !b.nlo) return;
            total = a.total + b.total;
            if (!full || a.nlo < 0 || b.nlo < 0) {
                nlo = -1;
                return;
            }
            nlo = (lo == a.lo ? a.nlo : 0) + (lo == b.lo ? b.nlo : 0);
            nhi = (hi == a.hi ? a.nhi : 0) + (hi == b.hi ? b.nhi : 0);
            lo2 = min(lo == a.lo ? a.lo2 : a.lo, lo == b.lo ? b.lo2 : b.lo);
            hi2 = max(hi == a.hi ? a.hi2 : a.hi, hi == b.hi ? b.hi2 : b.hi);
        }
    };

    struct Tree {
        vector<T> raw;
        vector<Node> d;
        // 行きがけ順に詰める。左部分木は常に完全二分木で 2*m/block-1 節点。
        static int left_size(int len) { return 1 << (31 - __builtin_clz(len - 1)); }
        static int right(int k, int m) { return k + 2 * (m / block); }
        void init(vector<T> a) {
            raw = move(a);
            d.resize(2 * ((raw.size() + block - 1) / block));
            if (!raw.empty()) build(0, 0, raw.size());
        }
        void build(int k, int start, int len) {
            if (len <= block) {
                auto it = raw.begin() + start;
                auto [lo, hi] = minmax_element(it, it + len);
                d[k].lo = *lo;
                d[k].hi = *hi;
                finish(d[k], start, len);
                return;
            }
            int m = left_size(len), j = right(k, m);
            build(k + 1, start, m);
            build(j, start + m, len - m);
            d[k].join(d[k + 1], d[j], len, true);
        }
        void finish(Node& p, int start, int len) {
            if (p.lo == p.hi) return p.flat(p.lo, len);
            T total = 0, a = LLONG_MAX, b = LLONG_MIN;
            int na = 0, nb = 0;
            for (int i = 0; i < len; i++) {
                T x = clamp(raw[start + i] + p.add, p.lo, p.hi);
                total += x;
                if (x == p.lo)
                    ++na;
                else
                    a = min(a, x);
                if (x == p.hi)
                    ++nb;
                else
                    b = max(b, x);
            }
            p.total = total;
            p.lo2 = a;
            p.hi2 = b;
            p.nlo = na;
            p.nhi = nb;
        }
        void push(int k, int m, int len, bool updating) {
            Node& p = d[k];
            if (!p.clip && !p.add && !p.split && p.lo != p.hi) return;
            d[k + 1].inherit(p, 0, m, updating);
            d[right(k, m)].inherit(p, m, len - m, updating);
            p.add = 0;
            p.clip = false;
            p.split = 0;
        }
        void repair(int k, int start, int len) {
            if (d[k].nlo > 0) return;
            if (len <= block) return finish(d[k], start, len);
            int m = left_size(len), j = right(k, m);
            push(k, m, len, false);
            repair(k + 1, start, m);
            repair(j, start + m, len - m);
            d[k].join(d[k + 1], d[j], len, true);
        }
        void ensure_sum() {
            if (!d.empty() && !d[0].nlo) repair(0, 0, raw.size());
        }

        template <Update op> static T map_value(T v, T x) {
            if constexpr (op == Chmin) return min(v, x);
            if constexpr (op == Chmax) return max(v, x);
            if constexpr (op == Add) return v + x;
            return x;
        }
        template <Update op> void edit(Node& p, int start, int len, int l, int r, T x) {
            T lo = LLONG_MAX, hi = LLONG_MIN, sum = 0;
            for (int i = 0; i < len; i++) {
                T v = p.value(raw[start + i], i);
                if (l <= i && i < r) v = map_value<op>(v, x);
                raw[start + i] = v;
                lo = min(lo, v);
                hi = max(hi, v);
                sum += v;
            }
            if (lo == hi) return p.flat(lo, len);
            p.lo = lo;
            p.hi = hi;
            p.total = sum;
            p.nlo = -1;
            p.add = 0;
            p.clip = false;
            p.split = 0;
        }
        template <Update op> void update(int k, int start, int len, int l, int r, T x) {
            Node& p = d[k];
            if ((op == Chmin && p.hi <= x) || (op == Chmax && p.lo >= x)) return;
            if (!l && r == len) {
                if constexpr (op == Chmin) return p.cap(x, len);
                if constexpr (op == Chmax) return p.floor_at(x, len);
                if constexpr (op == Add) return p.shift(x, len);
                return p.flat(x, len);
            }
            if (p.lo == p.hi) {
                T y = map_value<op>(p.lo, x);
                if (!l) return p.runs(y, p.lo, r, len);
                if (r == len) return p.runs(p.lo, y, l, len);
            }
            if (len <= block) return edit<op>(p, start, len, l, r, x);
            int m = left_size(len), j = right(k, m);
            push(k, m, len, true);
            if (l < m) update<op>(k + 1, start, m, l, min(m, r), x);
            if (r > m) update<op>(j, start + m, len - m, max(0, l - m), r - m, x);
            p.join(d[k + 1], d[j], len, false);
        }
        template <Update op> bool change(int l, int r, T x) {
            if (l == r || (op == Chmin && d[0].hi <= x) || (op == Chmax && d[0].lo >= x))
                return false;
            update<op>(0, 0, raw.size(), l, r, x);
            return l != 0 || r != (int)raw.size();
        }
        template <Query q> static T combine(T a, T b) {
            if constexpr (q == Sum) return a + b;
            if constexpr (q == Min) return min(a, b);
            return max(a, b);
        }
        template <Query q> static T repeat(T x, int len) { return q == Sum ? x * len : x; }
        template <Query q> T read(int k, int start, int len, int l, int r) {
            Node& p = d[k];
            if (!l && r == len) {
                if constexpr (q == Min) return p.lo;
                if constexpr (q == Max) return p.hi;
                if (!p.nlo) repair(k, start, len);
                return p.total;
            }
            if (p.lo == p.hi) return repeat<q>(p.lo, r - l);
            if (p.split) {
                int cut = abs(p.split);
                if (r <= cut) return repeat<q>(p.first(), r - l);
                if (l >= cut) return repeat<q>(p.last(), r - l);
                return combine<q>(repeat<q>(p.first(), cut - l), repeat<q>(p.last(), r - cut));
            }
            if (len <= block) {
                T ans = clamp(raw[start + l] + p.add, p.lo, p.hi);
                for (int i = l + 1; i < r; i++)
                    ans = combine<q>(ans, clamp(raw[start + i] + p.add, p.lo, p.hi));
                return ans;
            }
            int m = left_size(len), j = right(k, m);
            if (p.clip) push(k, m, len, false);
            T ans;
            if (r <= m)
                ans = read<q>(k + 1, start, m, l, r);
            else if (l >= m)
                ans = read<q>(j, start + m, len - m, l - m, r - m);
            else
                ans = combine<q>(read<q>(k + 1, start, m, l, m),
                                 read<q>(j, start + m, len - m, 0, r - m));
            return ans + repeat<q>(p.add, r - l);
        }
        template <Query q> T query(int l, int r) { return read<q>(0, 0, raw.size(), l, r); }
        void collect(int k, int start, int len, vector<T>& out) {
            Node& p = d[k];
            if (p.lo == p.hi) {
                fill_n(out.begin() + start, len, p.lo);
                return;
            }
            if (len <= block || p.split) {
                for (int i = 0; i < len; i++)
                    out[start + i] = p.value(raw[start + i], i);
                return;
            }
            int m = left_size(len);
            push(k, m, len, false);
            collect(k + 1, start, m, out);
            collect(right(k, m), start + m, len - m, out);
        }
        vector<T> values() {
            vector<T> out(raw.size());
            if (!out.empty()) collect(0, 0, raw.size(), out);
            return out;
        }
    };
    Tree low, high;
    vector<int> rank;
    int debt = 0, limit = 0;
    void reunite() {
        auto a = values();
        rank.clear();
        high = Tree{};
        low = Tree{};
        low.init(move(a));
    }
    template <Update op> void change(int l, int r, T x) {
        assert(0 <= l && l <= r && r <= n);
        if (l == r || (op == Add && !x)) return;
        if (rank.empty())
            low.change<op>(l, r, x);
        else {
            int a = rank[l], b = rank[r];
            bool u = low.change<op>(a, b, x), v = high.change<op>(l - a, r - b, x);
            if (u && v)
                ++debt;
            else if (u != v && debt)
                --debt;
            if (eager && debt >= limit) reunite();
        }
        if (eager) {
            low.ensure_sum();
            high.ensure_sum();
        }
    }
    template <Query q> T query(int l, int r) {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return q == Sum ? 0 : q == Min ? inf : -inf;
        if (q == Sum && !rank.empty() && debt >= limit) reunite();
        if (rank.empty()) return low.query<q>(l, r);
        int a = rank[l], b = rank[r];
        if (a == b) return high.query<q>(l - a, r - b);
        T x = low.query<q>(a, b);
        if (b - a == r - l) return x;
        return Tree::combine<q>(x, high.query<q>(l - a, r - b));
    }

public:
    int n;
    T inf;
    bool eager;
    explicit SegtreeBeats(vector<T> a, T inf = 1LL << 62, bool eager = false)
        : n(a.size()), inf(inf), eager(eager) {
        // 安定分割で同値区間数が半減するか、2 群の間隔が両群の幅の和より大きいときに分割。
        if (n >= 2) {
            auto [mn, mx] = minmax_element(a.begin(), a.end());
            T pivot = *mn + (__int128_t(*mx) - *mn) / 2;
            T last[2] = {inf, inf}, lmax = *mn, hmin = *mx;
            int runs = 0, projected = 0;
            for (int i = 0; i < n; i++) {
                int side = a[i] > pivot;
                if (side)
                    hmin = min(hmin, a[i]);
                else
                    lmax = max(lmax, a[i]);
                runs += i == 0 || a[i] != a[i - 1];
                projected += a[i] != last[side];
                last[side] = a[i];
            }
            if (2 * projected <= runs ||
                (runs > 2 &&
                 __int128_t(hmin) - lmax > (__int128_t(lmax) - *mn) + (__int128_t(*mx) - hmin))) {
                vector<T> b, c;
                rank.resize(n + 1);
                for (int i = 0; i < n; i++) {
                    (a[i] <= pivot ? b : c).push_back(a[i]);
                    rank[i + 1] = b.size();
                }
                limit = n / (32 - __builtin_clz(n)) + 1;
                low.init(move(b));
                high.init(move(c));
                return;
            }
        }
        low.init(move(a));
    }
    void range_chmin(int l, int r, T x) { change<Chmin>(l, r, x); }
    void range_chmax(int l, int r, T x) { change<Chmax>(l, r, x); }
    void range_add(int l, int r, T x) { change<Add>(l, r, x); }
    void range_update(int l, int r, T x) { change<Assign>(l, r, x); }
    T range_sum(int l, int r) { return query<Sum>(l, r); }
    T range_min(int l, int r) { return query<Min>(l, r); }
    T range_max(int l, int r) { return query<Max>(l, r); }
    void set(int i, T x) { range_update(i, i + 1, x); }
    T get(int i) { return range_min(i, i + 1); }
    T all_sum() { return range_sum(0, n); }
    T all_min() { return range_min(0, n); }
    T all_max() { return range_max(0, n); }
    vector<T> values() {
        auto a = low.values();
        if (rank.empty()) return a;
        auto b = high.values();
        vector<T> out(n);
        for (int i = 0; i < n; i++) {
            int k = rank[i];
            out[i] = rank[i + 1] != k ? a[k] : b[i - k];
        }
        return out;
    }
};
