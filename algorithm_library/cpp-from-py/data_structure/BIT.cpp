#ifndef CPP_FROM_PY_BIT
#define CPP_FROM_PY_BIT
#include <bits/stdc++.h>
using namespace std;

// すべて 0-index、半開区間 [l, r)。
struct RangeAddBIT {
    int n;
    vector<long long> b0, b1;
    explicit RangeAddBIT(int n) : n(n), b0(n), b1(n) {}
    explicit RangeAddBIT(const vector<long long>& a) : RangeAddBIT(a.size()) {
        for (int i = 0; i < n; i++) {
            long long d = a[i] - (i ? a[i - 1] : 0);
            b0[i] -= i * d;
            b1[i] += d;
            int j = i | (i + 1);
            if (j < n) {
                b0[j] += b0[i];
                b1[j] += b1[i];
            }
        }
    }
    void rangeadd(int l, int r, long long x) {
        assert(0 <= l && l <= r && r <= n);
        for (int i = l; i < n; i |= i + 1) {
            b0[i] -= l * x;
            b1[i] += x;
        }
        for (int i = r; i < n; i |= i + 1) {
            b0[i] += r * x;
            b1[i] -= x;
        }
    }
    long long prefix(int r) const {
        long long a = 0, b = 0;
        for (int i = r; i; i &= i - 1) {
            a += b0[i - 1];
            b += b1[i - 1];
        }
        return a + b * r;
    }
    long long sum(int l, int r) const { return prefix(r) - prefix(l); }
    // 非負列で累積和が w 以上になる最初の添字。見つからなければ n。
    int lower_bound(long long w) const {
        int p = 0;
        long long a = 0, b = 0;
        for (int step = n ? 1 << (31 - __builtin_clz(n)) : 0; step; step >>= 1) {
            int i = p + step;
            if (i <= n && a + b0[i - 1] + (b + b1[i - 1]) * i < w) {
                p = i;
                a += b0[i - 1];
                b += b1[i - 1];
            }
        }
        return p;
    }
};

template <bool Xor> struct Fenwick {
    int n;
    vector<long long> d;
    static long long combine(long long a, long long b) { return Xor ? a ^ b : a + b; }
    static long long diff(long long a, long long b) { return Xor ? a ^ b : a - b; }
    explicit Fenwick(int n) : n(n), d(n) {}
    explicit Fenwick(vector<long long> a) : n(a.size()), d(move(a)) {
        for (int i = 0; i < n; i++) {
            int j = i | (i + 1);
            if (j < n) d[j] = combine(d[j], d[i]);
        }
    }
    void add(int p, long long x) {
        assert(0 <= p && p < n);
        for (; p < n; p |= p + 1)
            d[p] = combine(d[p], x);
    }
    long long prod0(int r) const {
        long long x = 0;
        for (; r; r &= r - 1)
            x = combine(x, d[r - 1]);
        return x;
    }
    long long prod(int l, int r) const {
        assert(0 <= l && l <= r && r <= n);
        return diff(prod0(r), prod0(l));
    }
    long long get(int p) const { return prod(p, p + 1); }
    void set(int p, long long x) { add(p, diff(x, get(p))); }
};
using BIT = Fenwick<false>;
using XorBIT = Fenwick<true>;

// MinBIT は減少、MaxBIT は増加のみ。両向きの木で任意区間の極値を求める。
template <bool Max> struct ExtremeBIT {
    static constexpr long long e = Max ? -1000000000000000000LL : 1000000000000000000LL;
    static long long op(long long a, long long b) { return Max ? max(a, b) : min(a, b); }
    int n;
    vector<long long> a, b0, b1;
    explicit ExtremeBIT(vector<long long> v) : n(v.size()), a(move(v)), b0(n + 1, e), b1(n + 1, e) {
        for (int i = 1; i <= n; i++) {
            b0[i] = op(b0[i], a[i - 1]);
            int j = i + (i & -i);
            if (j <= n) b0[j] = op(b0[j], b0[i]);
        }
        for (int i = n; i; i--) {
            b1[i] = op(b1[i], a[i - 1]);
            int j = i & (i - 1);
            b1[j] = op(b1[j], b1[i]);
        }
    }
    void set(int p, long long x) {
        assert(0 <= p && p < n && op(a[p], x) == x);
        a[p] = x;
        for (int i = p + 1; i <= n && op(b0[i], x) != b0[i]; i += i & -i)
            b0[i] = x;
        for (int i = p + 1; i && op(b1[i], x) != b1[i]; i &= i - 1)
            b1[i] = x;
    }
    long long get(int p) const { return a[p]; }
    long long prod(int l, int r) const {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return e;
        long long res = e;
        ++l;
        while (l + (l & -l) <= r) {
            res = op(res, b1[l]);
            l += l & -l;
        }
        while (l < r) {
            res = op(res, b0[r]);
            r &= r - 1;
        }
        return op(res, a[l - 1]);
    }
    long long prod0(int r) const { return prod(0, r); }
};
using MinBIT = ExtremeBIT<false>;
using MaxBIT = ExtremeBIT<true>;
#endif
